#!/bin/bash

# =============================================================================
# Fix Script for Oriane Pipeline API Deployment Issues
# =============================================================================

set -euo pipefail

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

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

# Check the current deployment issues
log "Checking current deployment status..."

# Get current node architecture
NODE_ARCH=$(kubectl get nodes -o jsonpath='{.items[0].metadata.labels.kubernetes\.io/arch}')
log "Current node architecture: $NODE_ARCH"

# Check if image is compatible with node architecture
if [[ "$NODE_ARCH" == "arm64" ]]; then
    warning "Node is ARM64 but Docker image was built for AMD64. This is the main issue."
    
    # For now, let's delete the failing deployments and clean up
    log "Cleaning up failing deployments..."
    
    kubectl delete deployment oriane-pipeline-api-api -n pipeline --ignore-not-found=true
    kubectl delete deployment oriane-pipeline-api-worker -n pipeline --ignore-not-found=true
    kubectl delete deployment pipeline-api -n pipeline --ignore-not-found=true
    
    # Clean up old replicasets and pods
    kubectl delete replicaset --all -n pipeline
    kubectl delete pods --all -n pipeline
    
    success "Cleaned up failing deployments"
    
    log "The main issue is architecture mismatch between Docker image (AMD64) and node (ARM64)"
    log "To fix this, you need to either:"
    log "1. Build a multi-architecture Docker image that supports ARM64"
    log "2. Use AMD64 nodes in your EKS cluster"
    log "3. Use a different base image that supports ARM64"
    
    echo
    log "For now, the deployment has been cleaned up. The ECR image is ready for use with AMD64 nodes."
    echo
    log "To check node architecture: kubectl get nodes -o wide"
    log "To check available node pools: kubectl get nodepool"
    
else
    success "Node architecture is $NODE_ARCH - compatible with our Docker image"
    log "Re-applying deployments..."
    kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/deployment-cpu.yaml"
    kubectl apply -f "$PROJECT_ROOT/deploy/kubernetes/deployment-gpu.yaml"
fi

log "Deployment fix script completed"
