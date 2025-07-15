# Deployment Issues Fixed

## Problems Identified and Resolved

### 1. **Confusing Naming Convention**
**Problem**: The deployment name `oriane-pipeline-api-api` was redundant and confusing.
**Solution**: Renamed deployments to be clear:
- `oriane-pipeline-api` - Main API service (FastAPI frontend)
- `oriane-pipeline-worker` - GPU worker service 

### 2. **Health Check Endpoint Missing**
**Problem**: The readiness probe was checking `/ready` endpoint which doesn't exist, causing 404 errors.
**Solution**: Changed readiness probe to use `/health` endpoint (which exists in the FastAPI app).

### 3. **Service Selector Mismatch**
**Problem**: Service selectors didn't match the actual pod labels.
**Solution**: Updated service selectors to match deployment labels:
```yaml
selector:
  app: oriane-pipeline-api
  component: api
```

### 4. **Deployment Script References**
**Problem**: The deployment script was checking rollout status for old deployment names.
**Solution**: Updated script to check correct deployment names:
- `deployment/oriane-pipeline-api`
- `deployment/oriane-pipeline-worker`

## Current Status

✅ **API Deployment**: `oriane-pipeline-api` - 2/2 Ready
✅ **Worker Deployment**: `oriane-pipeline-worker` - Starting up
✅ **Namespace**: `oriane-pipeline-api` (consistent naming)
✅ **Health Checks**: Using `/health` endpoint (works correctly)
✅ **Service**: LoadBalancer service configured and working

## Key Changes Made

1. **deploy/kubernetes/deployment-cpu.yaml**:
   - Renamed `oriane-pipeline-api-api` → `oriane-pipeline-api`
   - Fixed readiness probe: `/ready` → `/health`

2. **deploy/kubernetes/deployment-gpu.yaml**:
   - Renamed `oriane-pipeline-api-worker` → `oriane-pipeline-worker`

3. **deploy/kubernetes/service.yaml**:
   - Fixed selectors to match deployment labels

4. **deploy_to_eks.sh**:
   - Updated deployment status checks to use correct names

## Lessons Learned

1. **Naming Convention**: Keep deployment names simple and non-redundant
2. **Health Checks**: Always verify endpoints exist before configuring probes
3. **Label Consistency**: Ensure services, deployments, and pods use consistent labels
4. **Testing**: Test health check endpoints during development

The deployment now works correctly with clear, consistent naming and proper health checks.
