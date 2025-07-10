#!/bin/bash

# =============================================================================
# Oriane Search API - EKS Deployment Script
# =============================================================================
# This script builds and deploys the search API to Amazon EKS
# 
# Prerequisites:
# - AWS CLI configured with appropriate permissions
# - kubectl configured for your EKS cluster
# - Docker installed and running
# - ECR repository created
#
# Usage:
#   ./deploy-eks.sh [OPTIONS]
#
# Options:
#   -r, --region REGION     AWS region (default: us-east-1)
#   -a, --account ACCOUNT   AWS account ID
#   -c, --cluster CLUSTER   EKS cluster name
#   -n, --namespace NS      Kubernetes namespace (default: search)
#   -t, --tag TAG          Docker image tag (default: latest)
#   -h, --help             Show this help message
#
# =============================================================================

set -euo pipefail

# Default values
AWS_REGION=${AWS_REGION:-"us-east-1"}
AWS_ACCOUNT_ID=${AWS_ACCOUNT_ID:-""}
EKS_CLUSTER_NAME=${EKS_CLUSTER_NAME:-""}
K8S_NAMESPACE=${K8S_NAMESPACE:-"search"}
IMAGE_TAG=${IMAGE_TAG:-"latest"}
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Help function
show_help() {
    cat << EOF
Oriane Search API - EKS Deployment Script

Usage: $0 [OPTIONS]

Options:
  -r, --region REGION     AWS region (default: us-east-1)
  -a, --account ACCOUNT   AWS account ID
  -c, --cluster CLUSTER   EKS cluster name
  -n, --namespace NS      Kubernetes namespace (default: search)
  -t, --tag TAG          Docker image tag (default: latest)
  -h, --help             Show this help message

Environment Variables:
  AWS_REGION            AWS region
  AWS_ACCOUNT_ID        AWS account ID
  EKS_CLUSTER_NAME      EKS cluster name
  K8S_NAMESPACE         Kubernetes namespace

Examples:
  $0 -a 123456789012 -c my-cluster
  $0 --account 123456789012 --cluster my-cluster --namespace search-prod
EOF
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -r|--region)
            AWS_REGION="$2"
            shift 2
            ;;
        -a|--account)
            AWS_ACCOUNT_ID="$2"
            shift 2
            ;;
        -c|--cluster)
            EKS_CLUSTER_NAME="$2"
            shift 2
            ;;
        -n|--namespace)
            K8S_NAMESPACE="$2"
            shift 2
            ;;
        -t|--tag)
            IMAGE_TAG="$2"
            shift 2
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        *)
            log_error "Unknown option: $1"
            show_help
            exit 1
            ;;
    esac
done

# Validate required parameters
if [[ -z "$AWS_ACCOUNT_ID" ]]; then
    log_error "AWS Account ID is required. Use -a or set AWS_ACCOUNT_ID environment variable."
    exit 1
fi

if [[ -z "$EKS_CLUSTER_NAME" ]]; then
    log_error "EKS Cluster Name is required. Use -c or set EKS_CLUSTER_NAME environment variable."
    exit 1
fi

# Derived variables
ECR_REGISTRY="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
ECR_REPOSITORY="search-api"
IMAGE_URI="${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}"

log_info "Starting deployment with the following configuration:"
log_info "  AWS Region: $AWS_REGION"
log_info "  AWS Account: $AWS_ACCOUNT_ID"
log_info "  EKS Cluster: $EKS_CLUSTER_NAME"
log_info "  Namespace: $K8S_NAMESPACE"
log_info "  Image Tag: $IMAGE_TAG"
log_info "  ECR Repository: $ECR_REPOSITORY"
log_info "  Image URI: $IMAGE_URI"

# Check prerequisites
check_prerequisites() {
    log_info "Checking prerequisites..."
    
    # Check AWS CLI
    if ! command -v aws &> /dev/null; then
        log_error "AWS CLI is not installed. Please install it first."
        exit 1
    fi
    
    # Check kubectl
    if ! command -v kubectl &> /dev/null; then
        log_error "kubectl is not installed. Please install it first."
        exit 1
    fi
    
    # Check Docker
    if ! command -v docker &> /dev/null; then
        log_error "Docker is not installed. Please install it first."
        exit 1
    fi
    
    # Check if Docker is running
    if ! docker info &> /dev/null; then
        log_error "Docker is not running. Please start Docker first."
        exit 1
    fi
    
    log_success "Prerequisites check passed"
}

# Configure kubectl for EKS
configure_kubectl() {
    log_info "Configuring kubectl for EKS cluster..."
    
    aws eks update-kubeconfig \
        --region "$AWS_REGION" \
        --name "$EKS_CLUSTER_NAME"
    
    # Test kubectl connection
    if ! kubectl cluster-info &> /dev/null; then
        log_error "Failed to connect to EKS cluster. Please check your configuration."
        exit 1
    fi
    
    log_success "kubectl configured successfully"
}

# Create ECR repository if it doesn't exist
create_ecr_repository() {
    log_info "Creating ECR repository if it doesn't exist..."
    
    aws ecr describe-repositories \
        --region "$AWS_REGION" \
        --repository-names "$ECR_REPOSITORY" &> /dev/null || {
        
        log_info "Creating ECR repository: $ECR_REPOSITORY"
        aws ecr create-repository \
            --region "$AWS_REGION" \
            --repository-name "$ECR_REPOSITORY" \
            --image-scanning-configuration scanOnPush=true
    }
    
    log_success "ECR repository ready"
}

# Build Docker image
build_image() {
    log_info "Building Docker image..."
    
    # Navigate to the project root (where Dockerfile expects to find the source)
    cd "$SCRIPT_DIR/../.."
    
    # Build the image
    docker build \
        -f api/search/Dockerfile \
        -t "$ECR_REPOSITORY:$IMAGE_TAG" \
        -t "$IMAGE_URI" \
        .
    
    log_success "Docker image built successfully"
}

# Push image to ECR
push_image() {
    log_info "Pushing image to ECR..."
    
    # Login to ECR
    aws ecr get-login-password --region "$AWS_REGION" | \
        docker login --username AWS --password-stdin "$ECR_REGISTRY"
    
    # Push the image
    docker push "$IMAGE_URI"
    
    log_success "Image pushed to ECR successfully"
}

# Create Kubernetes namespace
create_namespace() {
    log_info "Creating Kubernetes namespace..."
    
    kubectl create namespace "$K8S_NAMESPACE" --dry-run=client -o yaml | kubectl apply -f -
    
    log_success "Namespace '$K8S_NAMESPACE' ready"
}

# Deploy to Kubernetes
deploy_to_kubernetes() {
    log_info "Deploying to Kubernetes..."
    
    # Navigate back to the search API directory
    cd "$SCRIPT_DIR"
    
    # Update the deployment YAML with the correct image URI
    sed -i.bak "s|image: search-api:latest|image: $IMAGE_URI|g" k8s/deployment.yaml
    sed -i.bak "s|imagePullPolicy: Never|imagePullPolicy: IfNotPresent|g" k8s/deployment.yaml
    sed -i.bak "s|namespace: search-api|namespace: $K8S_NAMESPACE|g" k8s/*.yaml
    
    # Apply Kubernetes manifests
    kubectl apply -f k8s/configmap.yaml
    kubectl apply -f k8s/secret.yaml
    kubectl apply -f k8s/service.yaml
    kubectl apply -f k8s/deployment.yaml
    
    # Wait for deployment to be ready
    log_info "Waiting for deployment to be ready..."
    kubectl wait --for=condition=available --timeout=300s deployment/search-api -n "$K8S_NAMESPACE"
    
    log_success "Deployment completed successfully"
}

# Verify deployment
verify_deployment() {
    log_info "Verifying deployment..."
    
    # Check pod status
    kubectl get pods -n "$K8S_NAMESPACE" -l app=search-api
    
    # Check service status
    kubectl get svc -n "$K8S_NAMESPACE" -l app=search-api
    
    # Test health endpoint
    log_info "Testing health endpoint..."
    kubectl port-forward -n "$K8S_NAMESPACE" svc/search-api-service 8081:80 &
    PORT_FORWARD_PID=$!
    
    sleep 5
    
    if curl -f http://localhost:8081/health &> /dev/null; then
        log_success "Health check passed"
    else
        log_warning "Health check failed, but deployment may still be starting"
    fi
    
    kill $PORT_FORWARD_PID 2>/dev/null || true
}

# Cleanup function
cleanup() {
    log_info "Cleaning up temporary files..."
    
    # Restore original deployment files
    cd "$SCRIPT_DIR"
    if [[ -f k8s/deployment.yaml.bak ]]; then
        mv k8s/deployment.yaml.bak k8s/deployment.yaml
    fi
    
    # Find and restore any other .bak files
    find k8s/ -name "*.bak" -exec sh -c 'mv "$1" "${1%.bak}"' _ {} \;
}

# Main deployment function
main() {
    log_info "Starting Oriane Search API deployment to EKS..."
    
    # Set up cleanup trap
    trap cleanup EXIT
    
    check_prerequisites
    configure_kubectl
    create_ecr_repository
    build_image
    push_image
    create_namespace
    deploy_to_kubernetes
    verify_deployment
    
    log_success "Deployment completed successfully!"
    log_info "You can access the API using:"
    log_info "  kubectl port-forward -n $K8S_NAMESPACE svc/search-api-service 8081:80"
    log_info "  curl http://localhost:8081/health"
}

# Run main function
main "$@"
