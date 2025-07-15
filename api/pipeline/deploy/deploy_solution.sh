#!/bin/bash

# =============================================================================
# Complete Solution Script for Oriane Pipeline API Deployment
# =============================================================================

set -euo pipefail

# Colors for output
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

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")" 

# Load environment variables
source "$PROJECT_ROOT/.env"

# Configuration
ECR_REGISTRY="$(aws sts get-caller-identity --query Account --output text).dkr.ecr.${AWS_REGION}.amazonaws.com"
IMAGE_NAME="oriane-pipeline-api"
IMAGE_TAG="${API_VERSION:-latest}-$(git rev-parse --short HEAD)"
ARM64_IMAGE_TAG="${IMAGE_TAG}-arm64"
ECR_ARM64_IMAGE_URI="${ECR_REGISTRY}/${IMAGE_NAME}:${ARM64_IMAGE_TAG}"

log "=== Oriane Pipeline API Deployment Solution ==="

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
    log "Building ARM64 image using buildx..."
    docker buildx build \
        --platform linux/arm64 \
        -t "${IMAGE_NAME}:${ARM64_IMAGE_TAG}" \
        -f "$PROJECT_ROOT/deploy/docker/Dockerfile" \
        --target prod \
        --load \
        "$PROJECT_ROOT"
    
    # Tag for ECR
    docker tag "${IMAGE_NAME}:${ARM64_IMAGE_TAG}" "${ECR_ARM64_IMAGE_URI}"
    
    # Push to ECR
    log "Pushing ARM64 image to ECR..."
    aws ecr get-login-password --region "${AWS_REGION}" | docker login --username AWS --password-stdin "${ECR_REGISTRY}"
    docker push "${ECR_ARM64_IMAGE_URI}"
    
    success "ARM64 image built and pushed to ${ECR_ARM64_IMAGE_URI}"
    
    # Update deployment files to use ARM64 image
    log "Updating deployment files to use ARM64 image..."
    sed -i "s|image:.*|image: ${ECR_ARM64_IMAGE_URI}|" "$PROJECT_ROOT/deploy/kubernetes/deployment-cpu.yaml"
    sed -i "s|image:.*|image: ${ECR_ARM64_IMAGE_URI}|" "$PROJECT_ROOT/deploy/kubernetes/deployment-gpu.yaml"
    
else
    log "Node is AMD64 - using existing image"
    # Update deployment files to use AMD64 image
    AMD64_IMAGE_URI="${ECR_REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}"
    sed -i "s|image:.*|image: ${AMD64_IMAGE_URI}|" "$PROJECT_ROOT/deploy/kubernetes/deployment-cpu.yaml"
    sed -i "s|image:.*|image: ${AMD64_IMAGE_URI}|" "$PROJECT_ROOT/deploy/kubernetes/deployment-gpu.yaml"
fi

# Apply the deployments
log "Applying Kubernetes deployments..."
kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/deployment-cpu.yaml"
kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/deployment-gpu.yaml"

# Wait for deployments to be ready
log "Waiting for deployments to be ready..."
kubectl rollout status deployment/oriane-pipeline-api-api -n pipeline --timeout=300s
kubectl rollout status deployment/oriane-pipeline-api-worker -n pipeline --timeout=300s

# Check final status
log "Checking final deployment status..."
kubectl get pods -n pipeline
kubectl get services -n pipeline

success "Deployment completed successfully!"
log "You can check the service status with: kubectl get svc -n pipeline"
log "To port-forward the service: kubectl port-forward svc/pipeline-api-service -n pipeline 8000:8000"
