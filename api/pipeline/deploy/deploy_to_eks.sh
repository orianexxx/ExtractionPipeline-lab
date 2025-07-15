#!/bin/bash

# =============================================================================
# Enhanced Deployment Script for Oriane Pipeline API to AWS EKS
# =============================================================================
# This script automates the deployment with architecture detection and
# multi-platform build support.
# =============================================================================

set -euo pipefail

# --- Configuration ---

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")" 

# Load environment variables from .env file
if [ ! -f "$PROJECT_ROOT/.env" ]; then
    echo "[ERROR] .env file not found at $PROJECT_ROOT/.env. Please create one with the required configuration." >&2
    exit 1
fi
source "$PROJECT_ROOT/.env"

# EKS and AMI configuration
EKS_VERSION="${EKS_VERSION:-1.33}"
AMI_FAMILY="${AMI_FAMILY:-AmazonLinux2023}"

# ECR and Image configuration
AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_REGISTRY="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
IMAGE_NAME="oriane-pipeline-api"
IMAGE_TAG=${API_VERSION:-latest}-$(git rev-parse --short HEAD)

# Kubernetes configuration
K8S_NAMESPACE="pipeline"
K8S_CPU_DEPLOYMENT_FILE="$PROJECT_ROOT/deploy/kubernetes/deployment-cpu.yaml"
K8S_GPU_DEPLOYMENT_FILE="$PROJECT_ROOT/deploy/kubernetes/deployment-gpu.yaml"

# --- Colors for output ---
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')] $1${NC}"
}

success() {
    echo -e "${GREEN}[SUCCESS] $1${NC}"
}

warning() {
    echo -e "${YELLOW}[WARNING] $1${NC}"
}

error() {
    echo -e "${RED}[ERROR] $1${NC}" >&2
    exit 1
}

# --- Functions ---

check_prerequisites() {
    log "Checking for required tools (aws, kubectl, docker)..."
    command -v aws > /dev/null 2>&1 || error "aws-cli is not installed. Please install and configure it."
    command -v kubectl > /dev/null 2>&1 || error "kubectl is not installed. Please install it."
    command -v docker > /dev/null 2>&1 || error "docker is not installed. Please install it."
    success "All required tools are present."
}

detect_architecture_and_build() {
    # Check current node architecture
    NODE_ARCH=$(kubectl get nodes -o jsonpath='{.items[0].metadata.labels.kubernetes\.io/arch}')
    log "Current node architecture: $NODE_ARCH"
    
    if [[ "$NODE_ARCH" == "arm64" ]]; then
        log "Building ARM64 compatible Docker image..."
        
        # Check if Docker buildx is available
        if ! docker buildx version > /dev/null 2>&1; then
            error "Docker buildx is not available. Please install Docker with buildx support."
        fi
        
        # Create a new builder instance for multi-platform builds
        docker buildx create --name multi-arch-builder --use || true
        
        # Build ARM64 image
        ARM64_IMAGE_TAG="${IMAGE_TAG}-arm64"
        ECR_IMAGE_URI="${ECR_REGISTRY}/${IMAGE_NAME}:${ARM64_IMAGE_TAG}"
        
        log "Building ARM64 image using buildx..."
        docker buildx build \
            --platform linux/arm64 \
            -t "${IMAGE_NAME}:${ARM64_IMAGE_TAG}" \
            -f "$PROJECT_ROOT/deploy/docker/Dockerfile" \
            --target prod \
            --load \
            "$PROJECT_ROOT"
        
        # Tag for ECR
        docker tag "${IMAGE_NAME}:${ARM64_IMAGE_TAG}" "${ECR_IMAGE_URI}"
        
    else
        log "Node is AMD64 - building standard image"
        ECR_IMAGE_URI="${ECR_REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}"
        
        log "Building Docker image: ${IMAGE_NAME}:${IMAGE_TAG}"
        docker build -t "${IMAGE_NAME}:${IMAGE_TAG}" -f "$PROJECT_ROOT/deploy/docker/Dockerfile" "$PROJECT_ROOT" --target prod
        
        # Tag for ECR
        docker tag "${IMAGE_NAME}:${IMAGE_TAG}" "${ECR_IMAGE_URI}"
    fi
    
    log "Tagging image for ECR: ${ECR_IMAGE_URI}"
    
    log "Authenticating Docker with AWS ECR..."
    aws ecr get-login-password --region "${AWS_REGION}" | docker login --username AWS --password-stdin "${ECR_REGISTRY}"
    
    log "Pushing image to ECR..."
    docker push "${ECR_IMAGE_URI}"
    success "Docker image pushed to ${ECR_IMAGE_URI}"
}

update_and_apply_manifests() {
    log "Updating and applying Kubernetes manifests..."
    
    # Create namespace if it doesn't exist
    if ! kubectl get namespace "${K8S_NAMESPACE}" > /dev/null 2>&1; then
        log "Namespace '${K8S_NAMESPACE}' not found. Creating it..."
        kubectl create namespace "${K8S_NAMESPACE}"
    fi
    
    # Create ConfigMap from .env file
    log "Creating/updating ConfigMap and Secret from .env file..."
    kubectl create configmap "${IMAGE_NAME}-config" --from-env-file="$PROJECT_ROOT/.env" -n "${K8S_NAMESPACE}" --dry-run=client -o yaml | kubectl apply -f -

    # Create a generic secret for the DB password, etc.
    kubectl create secret generic "${IMAGE_NAME}-secrets" \
        --from-literal=DB_PASSWORD="${DB_PASSWORD}" \
        --from-literal=API_KEY="${API_KEY}" \
        --from-literal=QDRANT_KEY="${QDRANT_KEY}" \
        -n "${K8S_NAMESPACE}" --dry-run=client -o yaml | kubectl apply -f - 

    # Update image URI in deployment files
    log "Setting image in Kubernetes deployments to ${ECR_IMAGE_URI}"
    sed -i "s|image:.*|image: ${ECR_IMAGE_URI}|" "${K8S_CPU_DEPLOYMENT_FILE}"
    sed -i "s|image:.*|image: ${ECR_IMAGE_URI}|" "${K8S_GPU_DEPLOYMENT_FILE}"
    
    # Apply the manifests
    log "Applying CPU deployment..."
    kubectl apply -f "${K8S_CPU_DEPLOYMENT_FILE}"

    log "Applying GPU deployment..."
    kubectl apply -f "${K8S_GPU_DEPLOYMENT_FILE}"
    
    # Apply Nvidia device plugin if not already present
    if ! kubectl get daemonset -n kube-system nvidia-device-plugin-daemonset 2>/dev/null; then
        log "Applying NVIDIA device plugin DaemonSet..."
        kubectl apply -f https://raw.githubusercontent.com/NVIDIA/k8s-device-plugin/v0.14.0/nvidia-device-plugin.yml
    fi

    log "Applying other manifests (service, autoscaler, etc.)..."
    kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/service.yaml"
    kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/hpa.yaml"

    success "Kubernetes manifests applied successfully."
}

deploy_status() {
    log "Checking deployment status..."
    kubectl get deployments -n "${K8S_NAMESPACE}"
    log "Waiting for deployments to be ready..."
    kubectl rollout status deployment/"${IMAGE_NAME}-api" -n "${K8S_NAMESPACE}" --timeout=300s
    kubectl rollout status deployment/"${IMAGE_NAME}-worker" -n "${K8S_NAMESPACE}" --timeout=300s
    
    success "All deployments are ready!"
    log "You can access the service via the configured Ingress or by port-forwarding:"
    echo "kubectl port-forward svc/${IMAGE_NAME}-service -n ${K8S_NAMESPACE} 8000:8000"
}

# --- Main Execution ---

main() {
    log "=== Enhanced Oriane Pipeline API Deployment ==="
    check_prerequisites
    detect_architecture_and_build
    update_and_apply_manifests
    deploy_status
    
    log "Deployment to EKS cluster '${CLUSTER_NAME}' is complete!"
}

main "$@"
