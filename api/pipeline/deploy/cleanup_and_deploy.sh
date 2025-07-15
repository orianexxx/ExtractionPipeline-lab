#!/usr/bin/env bash
set -euo pipefail

# Script to clean up EKS cluster completely and redeploy fresh
# Author: Alex Colls

CLUSTER_NAME="oriane-pipeline-api-cluster"
AWS_REGION="us-east-1"

echo "Starting cleanup and fresh deployment process..."

# Function to wait for stack deletion
wait_for_stack_deletion() {
    local stack_name=$1
    echo "Waiting for stack $stack_name to be deleted..."
    
    while true; do
        status=$(aws cloudformation describe-stacks --stack-name "$stack_name" --region "$AWS_REGION" --query 'Stacks[0].StackStatus' --output text 2>/dev/null || echo "DELETED")
        
        if [ "$status" == "DELETED" ]; then
            echo "Stack $stack_name has been deleted successfully"
            break
        elif [ "$status" == "DELETE_COMPLETE" ]; then
            echo "Stack $stack_name deletion completed"
            break
        elif [ "$status" == "DELETE_FAILED" ]; then
            echo "Stack $stack_name deletion failed! Please check AWS console."
            exit 1
        else
            echo "Stack $stack_name status: $status - waiting..."
            sleep 10
        fi
    done
}

# Delete all nodegroup stacks first
echo "Deleting all nodegroup stacks..."
for stack in $(aws cloudformation list-stacks --region "$AWS_REGION" --query "StackSummaries[?contains(StackName, 'oriane-pipeline-api-cluster-nodegroup') && StackStatus != 'DELETE_COMPLETE'].StackName" --output text); do
    if [ -n "$stack" ]; then
        echo "Deleting nodegroup stack: $stack"
        aws cloudformation delete-stack --stack-name "$stack" --region "$AWS_REGION" || true
    fi
done

# Wait for nodegroup stacks to be deleted
echo "Waiting for nodegroup stacks to be deleted..."
sleep 30

# Check if nodegroup stacks are deleted
for stack in $(aws cloudformation list-stacks --region "$AWS_REGION" --query "StackSummaries[?contains(StackName, 'oriane-pipeline-api-cluster-nodegroup') && StackStatus != 'DELETE_COMPLETE'].StackName" --output text); do
    if [ -n "$stack" ]; then
        wait_for_stack_deletion "$stack"
    fi
done

# Delete the cluster stack
echo "Deleting cluster stack..."
aws cloudformation delete-stack --stack-name "eksctl-oriane-pipeline-api-cluster-cluster" --region "$AWS_REGION" || true

# Wait for cluster stack deletion
wait_for_stack_deletion "eksctl-oriane-pipeline-api-cluster-cluster"

echo "All stacks have been deleted successfully!"
echo "Starting fresh deployment..."

# Get the script directory and run the deployment script
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 

# Run the deployment script
bash "$SCRIPT_DIR/deploy_to_eks.sh"

echo "Deployment completed!"
