#!/bin/bash

# =============================================================================
# Create Additional Node Groups for EKS Cluster
# =============================================================================

set -euo pipefail

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")" 

source "$PROJECT_ROOT/.env"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Obtain the latest EKS Optimized GPU AMI for AL2023
GPU_AMI_ID=$(aws ssm get-parameters \
  --names "/aws/service/eks/optimized-ami/${EKS_VERSION}/amazon-linux-2023-gpu/recommended/image_id" \
  --query 'Parameters[0].Value' --output text)

# Sanity check - ensure GPU_AMI_ID is not empty
if [[ -z "$GPU_AMI_ID" || "$GPU_AMI_ID" == "None" ]]; then
    echo -e "${RED}[ERROR] Failed to retrieve GPU AMI ID for EKS version ${EKS_VERSION}. Please check:${NC}"
    echo -e "${RED}  - EKS_VERSION is set correctly in .env file${NC}"
    echo -e "${RED}  - The specified EKS version supports AL2023 GPU AMIs${NC}"
    echo -e "${RED}  - AWS credentials have necessary permissions${NC}"
    exit 1
fi

log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')] $1${NC}"
}

success() {
    echo -e "${GREEN}[SUCCESS] $1${NC}"
}

log "Using GPU AMI ID: $GPU_AMI_ID for EKS version ${EKS_VERSION}"

# Check if we want to create traditional node groups
log "Current cluster is using EKS Auto Mode with built-in node pools"
log "Do you want to create additional managed node groups? (y/n)"
read -r response

if [[ "$response" != "y" ]]; then
    log "Skipping node group creation. EKS Auto Mode will scale automatically."
    exit 0
fi

# Create CPU node group
log "Creating CPU node group..."
aws eks create-nodegroup \
    --cluster-name "${CLUSTER_NAME}" \
    --nodegroup-name "cpu-nodes" \
    --node-role "${NODE_ROLE_NAME}" \
    --subnets $(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$(aws eks describe-cluster --name ${CLUSTER_NAME} --query 'cluster.resourcesVpcConfig.vpcId' --output text)" --query 'Subnets[?MapPublicIpOnLaunch==`false`].SubnetId' --output text) \
    --instance-types c6g.large c6g.xlarge \
    --scaling-config minSize=1,maxSize=5,desiredSize=2 \
    --disk-size 50 \
    --ami-type AL2_ARM_64 \
    --capacity-type ON_DEMAND \
    --labels nodeType=cpu \
    --taints key=nodeType,value=cpu,effect=NO_SCHEDULE

# Create GPU node group (if needed)
log "Creating GPU node group..."
aws eks create-nodegroup \
    --cluster-name "${CLUSTER_NAME}" \
    --nodegroup-name "gpu-nodes" \
    --node-role "${NODE_ROLE_NAME}" \
    --subnets $(aws ec2 describe-subnets --filters "Name=vpc-id,Values=$(aws eks describe-cluster --name ${CLUSTER_NAME} --query 'cluster.resourcesVpcConfig.vpcId' --output text)" --query 'Subnets[?MapPublicIpOnLaunch==`false`].SubnetId' --output text) \
    --instance-types g4dn.xlarge g4dn.2xlarge \
    --scaling-config minSize=0,maxSize=3,desiredSize=1 \
    --disk-size 100 \
    --ami-type AL2_x86_64_GPU \
    --capacity-type ON_DEMAND \
    --labels nodeType=gpu \
    --taints key=nodeType,value=gpu,effect=NO_SCHEDULE \
    --image-id $GPU_AMI_ID

success "Node groups creation initiated. Check AWS console for status."
log "It may take 10-15 minutes for node groups to become ready."

# Apply Nvidia device plugin if not already present
if ! kubectl get daemonset -n kube-system nvidia-device-plugin-daemonset; then
  log "Applying NVIDIA device plugin DaemonSet..."
  kubectl apply -f https://raw.githubusercontent.com/NVIDIA/k8s-device-plugin/v0.14.0/nvidia-device-plugin.yml
fi
