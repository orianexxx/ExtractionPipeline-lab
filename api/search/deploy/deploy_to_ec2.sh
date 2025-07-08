#!/bin/bash

# WARNING: Make sure to have the ./keys/OrianeSearchAPIv1_dev.pem file.
# Email alex@oriane.xyz for authorization if missing.

# Make sure the connect script is executable
chmod +x ./connect_to_ec2.sh

# EC2 instance details
EC2_HOST="ec2-3-239-35-32.compute-1.amazonaws.com"
EC2_USER="ubuntu"
KEY_FILE="./keys/OrianeSearchAPIv1_dev.pem"
ECR_REPO="123456789012.dkr.ecr.us-east-1.amazonaws.com/oriane-search-api-v1:latest"

# Check if key file exists
if [ ! -f "$KEY_FILE" ]; then
    echo "Error: Key file $KEY_FILE not found!"
    echo "Please email alex@oriane.xyz for authorization if missing."
    exit 1
fi

echo "Connecting to EC2 instance and deploying container..."

# Execute commands on EC2 instance via SSH
ssh -i "$KEY_FILE" "$EC2_USER@$EC2_HOST" << 'EOF'
    # Login to ECR (this will prompt for credentials if needed)
    echo "Logging into ECR..."
    aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789012.dkr.ecr.us-east-1.amazonaws.com
    
    # Stop and remove existing container if running
    echo "Stopping existing container if running..."
    docker stop oriane-search-api 2>/dev/null || true
    docker rm oriane-search-api 2>/dev/null || true
    
    # Pull the latest image from ECR
    echo "Pulling latest image from ECR..."
    docker pull 123456789012.dkr.ecr.us-east-1.amazonaws.com/oriane-search-api-v1:latest
    
    # Run the new container
    echo "Starting new container..."
    docker run -d \
        --name oriane-search-api \
        -p 8000:8000 \
        --restart unless-stopped \
        123456789012.dkr.ecr.us-east-1.amazonaws.com/oriane-search-api-v1:latest
    
    # Verify container is running
    echo "Verifying container status..."
    docker ps | grep oriane-search-api
    
    echo "Container deployed and running on port 8000"
EOF

echo "Deployment completed!"
