"""
ExtractionPipeline API Main Module

This module serves as the main entry point for the pipeline processing API.
It re-uses the shared configuration from config.env_config to ensure consistency
between the search and pipeline services.
"""

import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from dotenv import load_dotenv
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables before importing settings
load_dotenv(".env", override=True)

# Import shared configuration and authentication
from auth.apikey import verify_api_key
from config.env_config import settings
from config.logging_config import configure_logging
from controllers.jobs import router as jobs_router

# Configure logging
log = configure_logging()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Application lifespan context manager.
    
    Handles startup and shutdown events for the pipeline API.
    """
    log.info("Starting ExtractionPipeline API...")
    log.info(f"API Name: {settings.api_name}")
    log.info(f"API Port: {settings.api_port}")
    log.info(f"Output Root: {settings.output_root}")
    log.info(f"Qdrant URL: {settings.qdrant_url}")
    
    # Initialize any startup tasks here
    # e.g., database connections, Redis connections, etc.
    
    yield
    
    # Cleanup tasks here
    log.info("Shutting down ExtractionPipeline API...")


# Create FastAPI application - initialized exactly like /search
app = FastAPI(
    title=settings.api_name + " Pipeline",
    description="API for processing video extraction pipeline tasks",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware identical to search service
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers placed in controllers/jobs.py
app.include_router(
    jobs_router,
    prefix="/jobs",
    tags=["Jobs"],
    dependencies=[Depends(verify_api_key)],
)


@app.get("/")
async def root():
    """Root endpoint for health check."""
    return {
        "message": "ExtractionPipeline API is running",
        "version": "0.1.0",
        "api_name": settings.api_name
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "api_name": settings.api_name,
        "version": "0.1.0"
    }


@app.get("/config")
async def get_config():
    """Get current configuration (non-sensitive values only)."""
    return {
        "api_name": settings.api_name,
        "api_port": settings.api_port,
        "output_root": str(settings.output_root),
        "max_workers": settings.max_workers,
        "batch_size": settings.batch_size,
        "sample_fps": settings.sample_fps,
        "crop_enabled": settings.crop_enabled,
        "dedup_enabled": settings.dedup_enabled,
        "collection": settings.collection,
        "dim": settings.dim,
        "clip_model": settings.clip_model
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=settings.api_port,
        reload=True,
        log_level="info"
    )
