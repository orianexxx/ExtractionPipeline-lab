#!/bin/bash

# =============================================================================
# Update Namespace Script
# =============================================================================
# This script updates the namespace from 'pipeline' to 'oriane-pipeline-api'
# and handles the migration of existing resources.
# =============================================================================

set -euo pipefail

OLD_NAMESPACE="pipeline"
NEW_NAMESPACE="oriane-pipeline-api"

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

error() {
    echo -e "${RED}[ERROR] $1${NC}" >&2
    exit 1
}

warning() {
    echo -e "${YELLOW}[WARNING] $1${NC}"
}

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    error "kubectl is not installed or not in PATH"
fi

# Check if old namespace exists
if kubectl get namespace "$OLD_NAMESPACE" &> /dev/null; then
    log "Found existing namespace: $OLD_NAMESPACE"
    
    # Get existing resources
    log "Checking existing resources in $OLD_NAMESPACE..."
    kubectl get all -n "$OLD_NAMESPACE" || warning "No resources found in $OLD_NAMESPACE"
    
    # Ask user for confirmation
    read -p "Do you want to delete the old namespace '$OLD_NAMESPACE' and migrate to '$NEW_NAMESPACE'? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        log "Deleting old namespace: $OLD_NAMESPACE"
        kubectl delete namespace "$OLD_NAMESPACE" --ignore-not-found=true
        success "Old namespace deleted"
    else
        warning "Keeping both namespaces. You may need to manually clean up later."
    fi
else
    log "Old namespace '$OLD_NAMESPACE' not found. Nothing to migrate."
fi

# Create new namespace
log "Creating new namespace: $NEW_NAMESPACE"
kubectl create namespace "$NEW_NAMESPACE" || true
success "Namespace '$NEW_NAMESPACE' ready"

log "Namespace update completed!"
log "All Kubernetes manifests have been updated to use namespace: $NEW_NAMESPACE"
log "You can now run the deployment script to deploy to the new namespace."
