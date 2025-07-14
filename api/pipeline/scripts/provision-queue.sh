#!/bin/bash

# =============================================================================
# Provision Message Queue Script
# =============================================================================
# This script provisions the message-queue layer used by the pipeline.
# Two mutually-exclusive back-ends are supported:
#   1. AWS SQS  – serverless, preferred (default)
#   2. RabbitMQ – Helm chart on an existing EKS cluster (in-cluster only)
#
# All commands are idempotent; re-running the script will not create
# duplicate resources.
#
# Usage:
#   /absolute/path/to/provision-queue.sh [sqs|rabbitmq]
#
# Environment variables (when selecting SQS):
#   AWS_REGION      – AWS region (e.g. us-east-1)
#   QUEUE_NAME      – Logical name for the SQS queue (default: pipeline-queue)
#   AWS_PROFILE     – Optional named profile for the AWS CLI.
#
# Environment variables (when selecting RabbitMQ):
#   RABBIT_RELEASE   – Helm release name    (default: pipeline-rabbitmq)
#   RABBIT_NAMESPACE – Kubernetes namespace (default: pipeline)
#
# Prerequisites:
#   • AWS CLI configured w/ credentials (for SQS)
#   • kubectl + helm configured for the target EKS cluster (for RabbitMQ)
# =============================================================================

set -euo pipefail

# -----------------------------------------------------------------------------
# Styling helpers
# -----------------------------------------------------------------------------
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log()      { echo -e "${GREEN}[INFO]${NC} $1"; }
warn()     { echo -e "${YELLOW}[WARN]${NC} $1"; }
error()    { echo -e "${RED}[ERROR]${NC} $1"; }
abort()    { error "$1"; exit 1; }

# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# -----------------------------------------------------------------------------
# Parameter parsing
# -----------------------------------------------------------------------------
SELECTION="${1:-sqs}"
SELECTION_LOWER=$(echo "$SELECTION" | tr '[:upper:]' '[:lower:]')

case "$SELECTION_LOWER" in
    sqs)       BACKEND="sqs" ;;
    rabbitmq)  BACKEND="rabbitmq" ;;
    *)         abort "Unknown option '$SELECTION'. Valid options are 'sqs' or 'rabbitmq'." ;;
esac

# -----------------------------------------------------------------------------
# Provision SQS
# -----------------------------------------------------------------------------
provision_sqs() {
    ! command_exists aws && abort "AWS CLI not installed."

    QUEUE_NAME="${QUEUE_NAME:-pipeline-queue}"
    AWS_REGION="${AWS_REGION:-$(aws configure get region || echo '')}"
    [[ -z "$AWS_REGION" ]] && abort "AWS_REGION not set and no default found via aws configure."

    log "Creating / updating standard SQS queue '$QUEUE_NAME' in region '$AWS_REGION' (FIFO=false) …"

    CREATE_OUTPUT=$(aws sqs create-queue \
        --queue-name "$QUEUE_NAME" \
        --attributes FifoQueue=false \
        --region "$AWS_REGION" 2>&1) || true

    if echo "$CREATE_OUTPUT" | grep -qi 'QueueAlreadyExists'; then
        warn "Queue already exists – skipping creation."
    else
        echo "$CREATE_OUTPUT" | grep -q 'https://' || abort "Failed to create queue: $CREATE_OUTPUT"
        log "Queue created successfully."
    fi

    QUEUE_URL=$(aws sqs get-queue-url --queue-name "$QUEUE_NAME" --region "$AWS_REGION" --query 'QueueUrl' --output text)
    QUEUE_ARN=$(aws sqs get-queue-attributes --queue-url "$QUEUE_URL" --attribute-name QueueArn --region "$AWS_REGION" --query 'Attributes.QueueArn' --output text)

    log "Queue URL: $QUEUE_URL"
    log "Queue ARN: $QUEUE_ARN"
    
    # Example IAM policy snippet (the user can attach this to roles)
    cat <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowPipelineToSendReceive",
      "Effect": "Allow",
      "Action": ["sqs:SendMessage", "sqs:ReceiveMessage", "sqs:DeleteMessage"],
      "Resource": "$QUEUE_ARN"
    }
  ]
}
EOF

    log "Remember to attach an IAM policy (example above) to the roles / services that need queue access."
}

# -----------------------------------------------------------------------------
# Provision RabbitMQ (Helm)
# -----------------------------------------------------------------------------
provision_rabbitmq() {
    for cmd in helm kubectl; do
        ! command_exists "$cmd" && abort "$cmd is not installed or not in PATH."
    done

    RABBIT_RELEASE="${RABBIT_RELEASE:-pipeline-rabbitmq}"
    RABBIT_NAMESPACE="${RABBIT_NAMESPACE:-pipeline}"

    log "Ensuring namespace '$RABBIT_NAMESPACE' exists …"
    kubectl get namespace "$RABBIT_NAMESPACE" >/dev/null 2>&1 || kubectl create namespace "$RABBIT_NAMESPACE"

    if ! helm repo list | grep -q '^bitnami\s'; then
        log "Adding Bitnami repo to Helm …"
        helm repo add bitnami https://charts.bitnami.com/bitnami
    fi
    helm repo update

    if helm status "$RABBIT_RELEASE" -n "$RABBIT_NAMESPACE" >/dev/null 2>&1; then
        warn "Helm release '$RABBIT_RELEASE' already exists – upgrading instead of installing."
        helm upgrade "$RABBIT_RELEASE" bitnami/rabbitmq \
            --namespace "$RABBIT_NAMESPACE" \
            --set auth.username=admin,auth.password=admin \
            --wait
    else
        log "Installing RabbitMQ via Helm …"
        helm install "$RABBIT_RELEASE" bitnami/rabbitmq \
            --namespace "$RABBIT_NAMESPACE" \
            --set auth.username=admin,auth.password=admin \
            --wait
    fi

    log "RabbitMQ provisioned. Use 'kubectl get svc -n $RABBIT_NAMESPACE' to discover endpoints."
}

# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
if [[ "$BACKEND" == "sqs" ]]; then
    provision_sqs
else
    provision_rabbitmq
fi

