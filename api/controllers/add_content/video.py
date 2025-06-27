from __future__ import annotations

"""Video controller

Provides thin convenience wrappers around the central CLIP embedding
utilities that live under `core/py/pipeline/src` so that the API layer
can stay agnostic of the underlying module layout.
"""

import uuid
from fastapi import APIRouter, UploadFile, File, BackgroundTasks, Path
from pydantic import BaseModel

# Assuming your s3 upload service can handle raw video uploads
try:
    from ...services import upload_to_s3, batch_service
except ImportError:
    from services import upload_to_s3, batch_service

router = APIRouter()

class VideoUploadResponse(BaseModel):
    message: str
    job_id: str
    video_code: str

@router.post("/{user_id}", response_model=VideoUploadResponse, status_code=202)
async def upload_video(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(..., description="The video file to upload."),
    user_id: str = Path(..., description="The ID of the user uploading the video.")
):
    """
    Accepts a video, uploads it to S3, and triggers the async processing pipeline.
    Returns immediately with a job ID.
    """
    video_bytes = await file.read()
    file_extension = file.filename.split('.')[-1] if '.' in file.filename else 'mp4'
    
    # Use a UUID for the video code to guarantee uniqueness
    video_code = f"{uuid.uuid4()}.{file_extension}"
    
    # The key where the raw video will be stored for the pipeline to pick up
    # This matches the format expected by `download_videos.py`
    s3_key = f"s3_upload/{video_code}/video.mp4"

    # 1. Upload raw video to S3
    upload_to_s3.upload_file_to_s3(file_bytes=video_bytes, object_name=s3_key)

    # 2. Trigger the AWS Batch job in the background
    job_id = batch_service.trigger_video_pipeline_job(video_code=video_code)
    
    return {
        "message": "Video accepted and is being processed.",
        "job_id": job_id,
        "video_code": video_code
    }
