# Search API Deployment Guide

This guide provides scripts and instructions for deploying the Visual Search API to both KinD (local testing) and EKS (production) environments.

## Prerequisites

- Docker installed and running
- kubectl installed and configured
- AWS CLI installed and configured (for EKS deployment)
- KinD installed (for local testing)
- NVIDIA GPU drivers (optional, for GPU acceleration)

## Quick Start

### Option 1: Interactive Menu
```bash
./scripts/run-all.sh
```

### Option 2: Manual Steps

1. **Setup KinD Cluster**
   ```bash
   ./scripts/setup-kind-cluster.sh
   ```

2. **Build and Deploy to KinD**
   ```bash
   ./scripts/build-and-deploy.sh
   ```

3. **Test the Deployment**
   ```bash
   ./scripts/test-search-api.sh
   ```

4. **Deploy to EKS (Optional)**
   ```bash
   ./scripts/deploy-to-eks.sh
   ```

5. **Cleanup KinD Cluster**
   ```bash
   ./scripts/cleanup-kind-cluster.sh
   ```

## Scripts Overview

### `setup-kind-cluster.sh`
- Creates a KinD cluster with GPU support if available
- Installs NVIDIA device plugin for GPU workloads
- Creates the `search-api` namespace
- Configures cluster for testing

### `build-and-deploy.sh`
- Builds the search API Docker image
- Loads the image into the KinD cluster
- Applies Kubernetes manifests (ConfigMap, Secret, Deployment, Service)
- Waits for deployment to be ready
- Performs basic health checks

### `test-search-api.sh`
- Runs comprehensive integration tests
- Tests health, root, and debug endpoints
- Validates service connectivity
- Reports test results

### `deploy-to-eks.sh`
- Builds and pushes Docker image to ECR
- Creates EKS-specific deployment with GPU support
- Deploys to existing EKS cluster
- Configures GPU node selection and tolerations

### `cleanup-kind-cluster.sh`
- Removes the KinD cluster
- Cleans up Docker images
- Removes configuration files
- Resets kubectl contexts

### `run-all.sh`
- Interactive menu for all operations
- Handles error checking and script execution
- Provides guided workflow

## Configuration

### Environment Variables
The search API uses the following environment variables (configured in `k8s/configmap.yaml`):

- `API_HOST`: Host to bind to (default: 0.0.0.0)
- `API_PORT`: Port to listen on (default: 8000)
- `API_NAME`: Service name (default: Visual Search API)
- `ENVIRONMENT`: Environment type (default: development)
- `NVIDIA_VISIBLE_DEVICES`: GPU visibility (default: all)
- `CORS_ORIGINS`: CORS allowed origins (default: *)

### Secrets
API credentials are stored in `k8s/secret.yaml`:
- `API_KEY`: Base64 encoded API key
- `API_PASSWORD`: Base64 encoded API password

## GPU Support

### KinD Cluster
- Automatically detects NVIDIA GPUs
- Mounts GPU devices and drivers
- Installs NVIDIA device plugin
- Configures GPU resource allocation

### EKS Cluster
- Uses GPU-enabled instance types (g4dn.xlarge)
- Configures node selectors for GPU nodes
- Sets GPU resource requests and limits
- Handles GPU-specific tolerations

## Troubleshooting

### Common Issues

1. **KinD cluster creation fails**
   - Check Docker is running
   - Verify GPU drivers are installed
   - Ensure no port conflicts

2. **Image build fails**
   - Check Dockerfile syntax
   - Verify dependencies are available
   - Ensure sufficient disk space

3. **Deployment fails**
   - Check resource limits
   - Verify namespace exists
   - Review pod logs for errors

4. **EKS deployment fails**
   - Verify AWS credentials
   - Check EKS cluster exists
   - Ensure ECR permissions

### Debugging Commands

```bash
# Check cluster status
kubectl get nodes
kubectl get pods -n search-api

# View logs
kubectl logs -n search-api deployment/search-api

# Check resource usage
kubectl top pods -n search-api

# Port forward for testing
kubectl port-forward -n search-api service/search-api-service 8080:80

# Test endpoints
curl http://localhost:8080/health
curl http://localhost:8080/debug/settings
```

## Architecture

### KinD Deployment
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Docker Host   │    │   KinD Cluster  │    │   Search API    │
│                 │    │                 │    │                 │
│  ┌───────────┐  │    │  ┌───────────┐  │    │  ┌───────────┐  │
│  │  Docker   │  │    │  │   Node    │  │    │  │    Pod    │  │
│  │  Engine   │  │    │  │           │  │    │  │           │  │
│  └───────────┘  │    │  └───────────┘  │    │  └───────────┘  │
│                 │    │                 │    │                 │
│  ┌───────────┐  │    │  ┌───────────┐  │    │  ┌───────────┐  │
│  │   GPU     │  │    │  │  Service  │  │    │  │  FastAPI  │  │
│  │ Drivers   │  │    │  │           │  │    │  │   Server  │  │
│  └───────────┘  │    │  └───────────┘  │    │  └───────────┘  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### EKS Deployment
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│      AWS        │    │   EKS Cluster   │    │      ECR        │
│                 │    │                 │    │                 │
│  ┌───────────┐  │    │  ┌───────────┐  │    │  ┌───────────┐  │
│  │    EC2    │  │    │  │  GPU Node │  │    │  │  Docker   │  │
│  │ Instances │  │    │  │           │  │    │  │  Registry │  │
│  └───────────┘  │    │  └───────────┘  │    │  └───────────┘  │
│                 │    │                 │    │                 │
│  ┌───────────┐  │    │  ┌───────────┐  │    │                 │
│  │    IAM    │  │    │  │  Search   │  │    │                 │
│  │   Roles   │  │    │  │    API    │  │    │                 │
│  └───────────┘  │    │  └───────────┘  │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## Next Steps

1. Test the deployment locally with KinD
2. Validate GPU acceleration (if available)
3. Deploy to EKS for production use
4. Configure monitoring and logging
5. Set up CI/CD pipeline for automated deployments

For more information, see the main README.md file.
