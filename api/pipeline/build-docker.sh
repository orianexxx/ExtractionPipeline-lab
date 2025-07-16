#!/bin/bash

# Exit script on error
set -euo pipefail

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")"

# Variables
IMAGE_NAME="pipeline-api"
DEV_CONTAINER_NAME="pipeline-api-dev"
PORT=8000

# Build the development Docker image
log() {
    echo -e "[INFO] $1"
}

log "Building Docker image..."
docker build --target dev -t $IMAGE_NAME:dev -f "$SCRIPT_DIR/deploy/docker/Dockerfile" "$PROJECT_ROOT"

# Run the Docker container
docker run -d --rm --name $DEV_CONTAINER_NAME -p $PORT:8000 $IMAGE_NAME:dev

# Basic test to verify the API is running on localhost
log "Testing the API..."

# Wait for a few seconds to ensure the server starts
sleep 5

if curl -sS http://localhost:$PORT/docs > /dev/null; then
    log "API is running successfully on http://localhost:$PORT"
    # Optionally, more tests can be added here
else
    echo "[ERROR] API test failed."
    # Stop the container in case of failure
    docker stop $DEV_CONTAINER_NAME
    exit 1
fi

# Run ENTRYPOINT path regression test
log "Running ENTRYPOINT path regression test..."
if docker exec $DEV_CONTAINER_NAME /app/tests/test_entrypoint_path.sh; then
    log "ENTRYPOINT path test passed"
else
    echo "[ERROR] ENTRYPOINT path test failed."
    docker stop $DEV_CONTAINER_NAME
    exit 1
fi

# Stop the container after test
docker stop $DEV_CONTAINER_NAME
log "Build and test completed successfully."
