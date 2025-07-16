#!/bin/bash

# Exit script on error
set -euo pipefail

# Load environment variables
source $(dirname "$0")/../.env

# Start the Docker development container
SCRIPT_DIR="$(dirname "$(realpath "$0")")" 
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Build and run the container
bash "$SCRIPT_DIR/../build-docker.sh"

# Sample job payload
JOB_PAYLOAD='[{"platform": "instagram", "code": "DHrbLqfv-ka"}]'

# Create a job
JOB_RESPONSE=$(curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d "$JOB_PAYLOAD" \
  http://localhost:$API_PORT/jobs)

JOB_ID=$(echo $JOB_RESPONSE | jq -r '.job_id')

if [ "$JOB_ID" == "null" ]; then
  echo "Failed to create job: $JOB_RESPONSE"
  exit 1
fi

echo "Job created with ID: $JOB_ID"

# Poll job status until completion
while true; do
  JOB_STATUS=$(curl -s -H "Authorization: Bearer $API_KEY" \
  http://localhost:$API_PORT/jobs/$JOB_ID | jq -r '.status')

  echo "Job status: $JOB_STATUS"

  if [[ "$JOB_STATUS" == "completed" || "$JOB_STATUS" == "failed" ]]; then
    break
  fi

  sleep 5

done

# Print job results
curl -s -H "Authorization: Bearer $API_KEY" \
  http://localhost:$API_PORT/jobs/$JOB_ID

# Stop and remove the Docker container
bash "$SCRIPT_DIR/../run-docker.sh"

