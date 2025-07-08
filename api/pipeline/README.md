# Pipeline API

## Overview
This is the pipeline processing API for the ExtractionPipeline project. It provides job management endpoints for processing video extraction pipeline tasks including video cropping, scene frames extraction, S3 storage, and frame embeddings extraction to remote Qdrant watched_frames collection.

## Features
- ✅ **Authentication**: Reuses auth/apikey.verify_api_key for dependency injection
- ✅ **FastAPI app**: Initialized exactly like /search (title = settings.api_name + " Pipeline")
- ✅ **CORS middleware**: Identical to search service configuration
- ✅ **Jobs router**: Includes routers placed in controllers/jobs.py
- ✅ **Shared configuration**: Uses config/env_config from search service
- ✅ **Virtual environment**: Isolated environment with all dependencies

## Setup
1. Create virtual environment: `python3 -m venv .venv`
2. Activate: `source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`

## Development
- Run server: `python main.py`
- View docs: `http://localhost:8000/docs`
- Test implementation: `python test_implementation.py`

## API Endpoints

### Jobs Management
- `GET /jobs/` - List all jobs
- `POST /jobs/` - Create a new job
- `GET /jobs/{job_id}` - Get job details
- `PUT /jobs/{job_id}` - Update job
- `DELETE /jobs/{job_id}` - Delete job
- `POST /jobs/{job_id}/start` - Start job execution
- `POST /jobs/{job_id}/stop` - Stop job execution

### Health & Status
- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /config` - Configuration details

## Authentication
All job endpoints require an API key in the `X-API-Key` header. The API key is configured through the `API_KEY` environment variable.

## Architecture
- **Symbolic Links**: auth/ and config/ are symlinked to ../search/ for shared components
- **Modular Design**: Controllers are separated into their own modules
- **Dependency Injection**: Uses FastAPI's dependency injection for authentication
- **Async Support**: Full async/await support for all endpoints

## Integration
This API is designed to handle API requests for core/py/pipeline/entrypoint.py, enabling:
- Full video cropping
- Scene frames extraction
- S3 oriane-frames storing
- Frame embeddings extraction and storing to remote Qdrant watched_frames collection
