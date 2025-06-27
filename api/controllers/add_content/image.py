from __future__ import annotations

"""Image controller

Provides thin convenience wrappers around the central CLIP embedding
utilities that live under `core/py/pipeline/src` so that the API layer
can stay agnostic of the underlying module layout.
"""

import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException, Path
from pydantic import BaseModel
from typing import List
from PIL import Image
import io

# Assuming your services can handle image uploads and processing
try:
    from services import embeddings_service, qdrant_service  # when 'services' is on PYTHONPATH
except ImportError:  # pragma: no cover – fallback for package-relative layout
    from ....services import embeddings_service, qdrant_service

router = APIRouter()

class ImageUploadResponse(BaseModel):
    message: str
    image_id: str
    status: str

class BatchImageUploadResponse(BaseModel):
    message: str
    successful_uploads: List[str]
    failed_uploads: List[dict]
    total_processed: int

@router.post("/{user_id}", response_model=ImageUploadResponse, status_code=201)
async def upload_image(
    file: UploadFile = File(..., description="The image file to upload."),
    user_id: str = Path(..., description="The ID of the user uploading the image.")
):
    """
    Accepts an image, processes it to generate embeddings, and stores it in Qdrant.
    Returns immediately with the image ID.
    """
    
    # Validate file type
    if not file.content_type or not file.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail="File must be an image.")
    
    try:
        # Read and validate image
        image_bytes = await file.read()
        if not image_bytes:
            raise HTTPException(status_code=400, detail="Empty image file.")
        
        # Convert bytes to PIL Image for processing
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if necessary (handles RGBA, grayscale, etc.)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid image file: {str(exc)}")
    
    # Generate unique image ID
    image_id = str(uuid.uuid4())
    
    try:
        # 1️⃣ Generate embedding for the image
        vector = embeddings_service.get_image_embedding(image)
        
        # 2️⃣ Prepare payload with metadata
        payload = {
            "user_id": user_id,
            "filename": file.filename,
            "content_type": file.content_type,
            "size_bytes": len(image_bytes),
            "image_mode": image.mode,
            "image_size": f"{image.width}x{image.height}",
            "upload_type": "single_image"
        }
        
        # 3️⃣ Store in Qdrant
        from qdrant_client import models
        import os
        
        collection_name = os.getenv("QDRANT_COLLECTION", "watched_frames")
        client = qdrant_service._client()
        
        # Create point for insertion
        point = models.PointStruct(
            id=image_id,
            vector=vector,
            payload=payload
        )
        
        # Insert the point
        client.upsert(
            collection_name=collection_name,
            points=[point]
        )
        
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to process and store image: {str(exc)}")
    
    return {
        "message": "Image uploaded and processed successfully.",
        "image_id": image_id,
        "status": "stored"
    }

@router.post("/batch/{user_id}", response_model=BatchImageUploadResponse, status_code=201)
async def upload_images_batch(
    files: List[UploadFile] = File(..., description="Multiple image files to upload."),
    user_id: str = Path(..., description="The ID of the user uploading the images.")
):
    """
    Accepts multiple images, processes them to generate embeddings, and stores them in Qdrant.
    Returns a summary of successful and failed uploads.
    """
    
    if not files:
        raise HTTPException(status_code=400, detail="No files provided.")
    
    if len(files) > 50:  # Reasonable limit for batch uploads
        raise HTTPException(status_code=400, detail="Too many files. Maximum 50 images per batch.")
    
    successful_uploads = []
    failed_uploads = []
    
    for file in files:
        try:
            # Validate file type
            if not file.content_type or not file.content_type.startswith('image/'):
                failed_uploads.append({
                    "filename": file.filename,
                    "error": "File must be an image."
                })
                continue
            
            # Read and validate image
            image_bytes = await file.read()
            if not image_bytes:
                failed_uploads.append({
                    "filename": file.filename,
                    "error": "Empty image file."
                })
                continue
            
            # Convert bytes to PIL Image for processing
            image = Image.open(io.BytesIO(image_bytes))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Generate unique image ID
            image_id = str(uuid.uuid4())
            
            # Generate embedding
            vector = embeddings_service.get_image_embedding(image)
            
            # Prepare payload with metadata
            payload = {
                "user_id": user_id,
                "filename": file.filename,
                "content_type": file.content_type,
                "size_bytes": len(image_bytes),
                "image_mode": image.mode,
                "image_size": f"{image.width}x{image.height}",
                "upload_type": "batch_image"
            }
            
            # Store in Qdrant
            from qdrant_client import models
            import os
            
            collection_name = os.getenv("QDRANT_COLLECTION", "watched_frames")
            client = qdrant_service._client()
            
            # Create point for insertion
            point = models.PointStruct(
                id=image_id,
                vector=vector,
                payload=payload
            )
            
            # Insert the point
            client.upsert(
                collection_name=collection_name,
                points=[point]
            )
            
            successful_uploads.append(image_id)
            
        except Exception as exc:
            failed_uploads.append({
                "filename": file.filename,
                "error": str(exc)
            })
    
    return {
        "message": f"Batch upload completed. {len(successful_uploads)} successful, {len(failed_uploads)} failed.",
        "successful_uploads": successful_uploads,
        "failed_uploads": failed_uploads,
        "total_processed": len(files)
    }
