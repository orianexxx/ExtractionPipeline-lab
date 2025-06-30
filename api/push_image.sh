#!/bin/bash

# Exit on any error
set -e

# Configuration
ACCOUNT_ID="509399609859"
AWS_REGION="us-east-1"
IMAGE_NAME="oriane-api-gpu"
VERSION="1.1.0"
ECR_REPO="${ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${IMAGE_NAME}"
ROLE="OrianeCollector"

# Get build metadata
BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
GIT_COMMIT=$(git rev-parse --short HEAD 2>/dev/null || echo "unknown")
GIT_BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "unknown")

# Colors for output (only if terminal supports it)
if [ -t 1 ]; then
  GREEN='\033[0;32m'
  YELLOW='\033[1;33m'
  NC='\033[0m' # No Color
else
  GREEN=''
  YELLOW=''
  NC=''
fi

# Cleanup function
cleanup() {
  echo -e "${YELLOW}Cleaning up temporary files...${NC}"
  rm -f "${IMAGE_NAME}.tar"
  echo -e "${GREEN}Cleanup complete${NC}"
}

echo -e "${YELLOW}Starting deployment process...${NC}"

# Create ECR repository if it doesn't exist
if ! aws ecr describe-repositories --repository-names "${IMAGE_NAME}" 2>/dev/null; then
  echo -e "${YELLOW}Creating ECR repository...${NC}"
  aws ecr create-repository --repository-name "${IMAGE_NAME}"
fi

# Authenticate Docker to ECR
echo -e "${YELLOW}Authenticating with ECR...${NC}"
aws ecr get-login-password --region "${AWS_REGION}" | docker login --username AWS --password-stdin "${ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"

# Force Docker to build in the right AWS ECR format
export DOCKER_BUILDKIT=0
export DOCKER_CLI_EXPERIMENTAL=enabled

# Get current directory and navigate to project root for build context
echo -e "${YELLOW}Setting build context to project root...${NC}"
ORIGINAL_DIR=$(pwd)
if [[ "$(basename $(pwd))" == "api" ]]; then
    cd ..
fi

# Build Docker image with proper context and build args
echo -e "${YELLOW}Building Docker image with GPU support...${NC}"
echo -e "Build details:"
echo -e "  - Image: ${IMAGE_NAME}:${VERSION}"
echo -e "  - Build Date: ${BUILD_DATE}"
echo -e "  - Git Commit: ${GIT_COMMIT}"
echo -e "  - Git Branch: ${GIT_BRANCH}"

if ! docker build \
  --platform linux/amd64 \
  --build-arg BUILD_DATE="${BUILD_DATE}" \
  --build-arg VERSION="${VERSION}" \
  --build-arg GIT_COMMIT="${GIT_COMMIT}" \
  --tag "${IMAGE_NAME}:latest" \
  --tag "${IMAGE_NAME}:${VERSION}" \
  --tag "${IMAGE_NAME}:${GIT_COMMIT}" \
  -f api/Dockerfile .; then
  echo "Error: Docker build failed"
  exit 1
fi

# Return to original directory
cd "${ORIGINAL_DIR}"

# Save Docker image to tar file
echo -e "${YELLOW}Saving Docker image to tar file...${NC}"
if ! docker save -o "${IMAGE_NAME}.tar" "${IMAGE_NAME}:latest"; then
  echo "Error: Failed to save Docker image"
  exit 1
fi

# Remove local Docker image to ensure a clean load
echo -e "${YELLOW}Removing local Docker image...${NC}"
docker rmi "${IMAGE_NAME}:latest" || true

# Load Docker image from tar file
echo -e "${YELLOW}Loading Docker image from tar file...${NC}"
if ! docker load -i "${IMAGE_NAME}.tar"; then
  echo "Error: Failed to load Docker image"
  exit 1
fi

# Tag and push images to ECR (multiple tags)
echo -e "${YELLOW}Tagging and pushing images to ECR...${NC}"

# Define tags to push
TAGS=("latest" "${VERSION}" "${GIT_COMMIT}")

# Ensure the source image exists
if ! docker image inspect "${IMAGE_NAME}:latest" > /dev/null 2>&1; then
  echo "Error: Source image ${IMAGE_NAME}:latest does not exist"
  exit 1
fi

# Tag and push each version
for tag in "${TAGS[@]}"; do
  echo -e "${YELLOW}Processing tag: ${tag}${NC}"
  
  # Remove any existing ECR tags
  docker rmi "${ECR_REPO}:${tag}" 2>/dev/null || true
  
  # Tag the image
  if ! docker tag "${IMAGE_NAME}:latest" "${ECR_REPO}:${tag}"; then
    echo "Error: Failed to tag image with ${tag}"
    exit 1
  fi
  
  # Push with timeout
  echo -e "${YELLOW}Pushing ${ECR_REPO}:${tag} (this may take a few minutes)...${NC}"
  if command -v timeout &> /dev/null; then
    timeout 3000 docker push "${ECR_REPO}:${tag}"
    status=$?
    if [ $status -eq 124 ]; then
      echo "Error: Docker push timed out after 50 minutes for tag ${tag}"
      exit 1
    elif [ $status -ne 0 ]; then
      echo "Error: Failed to push image with tag ${tag} to ECR"
      exit $status
    fi
  else
    if ! docker push "${ECR_REPO}:${tag}"; then
      echo "Error: Failed to push image with tag ${tag} to ECR"
      exit 1
    fi
  fi
  
  echo -e "${GREEN}Successfully pushed ${ECR_REPO}:${tag}${NC}"
done

# Clean up temporary files
cleanup

echo -e "${GREEN}Image deployment completed successfully!${NC}"
echo -e "${YELLOW}=== IMAGE SUMMARY ===${NC}"
echo -e "Repository: ${ECR_REPO}"
echo -e "Available tags:"
for tag in "${TAGS[@]}"; do
  echo -e "  - ${ECR_REPO}:${tag}"
done
echo -e "${YELLOW}====================${NC}"
echo -e "${GREEN}You can now use these images in your deployments!${NC}"
