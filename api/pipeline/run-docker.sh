#!/usr/bin/env bash
set -euo pipefail

# Script to run the Docker development container
# Author: Alex Colls

echo "Starting Docker development container..."

# Check if port 8000 is in use
if lsof -i :8000 >/dev/null 2>&1; then
    echo "Port 8000 is already in use. Finding and stopping processes..."
    PIDS=$(lsof -ti :8000 2>/dev/null || true)
    if [ -n "$PIDS" ]; then
        echo "Stopping processes: $PIDS"
        kill $PIDS
        sleep 2
    fi
fi

# Remove existing container if it exists
if docker ps -a --format '{{.Names}}' | grep -q "^pipeline-api-dev$"; then
    echo "Removing existing pipeline-api-dev container..."
    docker rm -f pipeline-api-dev
fi

# Get the script directory and project root
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Run the container with volume mount for development
echo "Starting pipeline-api-dev container..."
docker run -d \
    -p 8000:8000 \
    --name pipeline-api-dev \
    -v "$PROJECT_ROOT:/app/search" \
    pipeline-api:dev \
    bash -c "cd /app/search && export PYTHONPATH=/app/search/src:\$PYTHONPATH && python3 -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 --reload"

echo "Container started successfully!"
echo "API will be available at: http://localhost:8000"
echo "To view logs: docker logs -f pipeline-api-dev"
echo "To stop: docker stop pipeline-api-dev"
