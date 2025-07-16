"""
Model Preloader Module

This module provides functionality to preload the CLIP model during FastAPI startup
to avoid model loading delays when processing jobs.
"""

import os
import sys
import asyncio
from pathlib import Path
from typing import Optional

# Add the core pipeline directory to the path so we can import from it
# From: /home/quantium/labs/oriane/ExtractionPipeline/api/pipeline/src/core/models/model_preloader.py
# To:   /home/quantium/labs/oriane/ExtractionPipeline/core/py/pipeline
PIPELINE_CORE_DIR = Path(__file__).resolve().parents[5] / "core" / "py" / "pipeline"
sys.path.insert(0, str(PIPELINE_CORE_DIR))

from config.logging_config import configure_logging

# Configure logging
log = configure_logging()

class ModelPreloader:
    """Singleton class to manage model preloading"""
    
    _instance: Optional["ModelPreloader"] = None
    _model_loaded: bool = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    def get_instance(cls) -> "ModelPreloader":
        """Get the singleton instance"""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    async def preload_clip_model(self) -> None:
        """Preload the CLIP model during startup"""
        if self._model_loaded:
            log.info("CLIP model already loaded, skipping preload")
            return
            
        try:
            log.info("Starting CLIP model preload...")
            
            # Run the model loading in a thread to avoid blocking the event loop
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, self._load_model_sync)
            
            self._model_loaded = True
            log.info("✅ CLIP model preloaded successfully")
            
        except Exception as e:
            log.error(f"Failed to preload CLIP model: {e}")
            # Don't fail startup if model preload fails
            
    def _load_model_sync(self) -> None:
        """Synchronous model loading function"""
        try:
            # Import the model loading function from the pipeline core using direct file import
            import sys
            import importlib.util
            
            # Path to the infer_embeds module
            infer_embeds_path = PIPELINE_CORE_DIR / "src" / "infer_embeds.py"
            
            # Load the module specification
            spec = importlib.util.spec_from_file_location("infer_embeds", infer_embeds_path)
            if spec is None or spec.loader is None:
                raise ImportError(f"Cannot load module from {infer_embeds_path}")
            
            # Create and load the module
            infer_embeds = importlib.util.module_from_spec(spec)
            
            # Add the pipeline core directory to the path for dependencies
            if str(PIPELINE_CORE_DIR) not in sys.path:
                sys.path.insert(0, str(PIPELINE_CORE_DIR))
            
            # Execute the module
            spec.loader.exec_module(infer_embeds)
            
            # Get the _load_model function
            _load_model = infer_embeds._load_model
            
            # This will load the model and cache it in the global _MODEL variable
            model = _load_model()
            log.info(f"CLIP model loaded on device: {model.device}")
            
        except Exception as e:
            log.error(f"Error in synchronous model loading: {e}")
            log.error(f"Pipeline core dir: {PIPELINE_CORE_DIR}")
            log.error(f"infer_embeds path: {infer_embeds_path}")
            log.error(f"infer_embeds path exists: {infer_embeds_path.exists()}")
            raise
    
    def is_model_loaded(self) -> bool:
        """Check if the model is already loaded"""
        return self._model_loaded

# Global instance
_preloader = ModelPreloader()

async def preload_models() -> None:
    """Entry point for model preloading during FastAPI startup"""
    await _preloader.preload_clip_model()

def get_preloader() -> ModelPreloader:
    """Get the global preloader instance"""
    return _preloader
