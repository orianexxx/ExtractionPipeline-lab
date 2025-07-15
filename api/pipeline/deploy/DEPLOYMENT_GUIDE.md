# Oriane Pipeline API Deployment Guide

## How the `deploy_to_eks.sh` Script Works

The script is designed to be **incremental and idempotent**, meaning:

### ✅ **What it does on FIRST run:**
1. **Creates EKS Cluster** with Kubernetes 1.33
2. **Creates Node Groups**:
   - `oriane-pipeline-api-cpu-node` (3 t3.large nodes, 2-5 auto-scaling)
   - `oriane-pipeline-worker-gpu-node` (2 g4dn.xlarge nodes, 1-4 auto-scaling)
3. **Builds & Pushes Docker image** to ECR
4. **Deploys Kubernetes manifests** (deployments, services, HPA)
5. **Waits for rollout** to complete

### ✅ **What it does on SUBSEQUENT runs:**
1. **Skips cluster creation** (already exists)
2. **Skips node group creation** (already exist)
3. **Always builds & pushes new Docker image** with timestamp tag
4. **Updates deployments** with new image (triggers rolling update)
5. **Waits for rollout** to complete

### 🔄 **Image Versioning:**
- Each run creates a new image tag: `0.9.0-20250715-115230`
- This ensures **zero-downtime deployments** with rolling updates
- Old images are kept in ECR for rollback capability

### 🚀 **When to Use:**
- **Development**: Run after code changes to deploy updated API
- **Production**: Run for releases or configuration updates
- **Scaling**: Node groups will auto-scale based on demand

### 📋 **Prerequisites:**
- `.env` file with required configuration
- AWS CLI configured with appropriate permissions
- `eksctl` and `kubectl` installed
- Docker running

### 🎯 **Key Features:**
- **Kubernetes 1.33** for latest features
- **GPU support** for video processing workloads
- **Horizontal Pod Autoscaling** for CPU and memory
- **Load Balancer** for external access
- **Secrets management** for sensitive data
- **Zero-downtime deployments** with rolling updates

### 🔧 **Configuration:**
- **CPU Nodes**: Handle API requests and general workloads
- **GPU Nodes**: Process millions of videos with hardware acceleration
- **Scaling**: Automatically scales based on CPU/memory usage
- **Networking**: Load balancer exposes service on ports 80/443

### 📊 **Monitoring:**
```bash
# Check deployment status
kubectl get deployments -n pipeline

# Check pod status
kubectl get pods -n pipeline

# Check node utilization
kubectl top nodes
```

This design ensures **fast development cycles** while maintaining **production reliability**.
