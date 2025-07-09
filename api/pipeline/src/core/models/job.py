"""
Job Model and Storage Layer

This module provides the core job model, status enum, and storage layer for the extraction pipeline.
Includes JobStatus enum, Job dataclass, in-memory storage with asyncio.Lock for thread-safety,
and helper functions for job management.
"""

import asyncio
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Union
from uuid import UUID, uuid4


class JobStatus(Enum):
    """Job status enumeration"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Job:
    """
    Job dataclass representing a processing job in the extraction pipeline.
    
    Attributes:
        id: Unique identifier for the job
        items: List of items to be processed (each item is a dict)
        status: Current job status
        created_at: Timestamp when job was created
        updated_at: Timestamp when job was last updated
        log: Log messages from job execution
        progress: Progress percentage (0-100)
    """
    id: UUID
    items: List[dict]
    status: JobStatus
    created_at: datetime
    updated_at: datetime
    log: str = ""
    progress: int = 0
    
    def __post_init__(self):
        """Validate progress is within valid range"""
        if not 0 <= self.progress <= 100:
            raise ValueError("Progress must be between 0 and 100")


class JobStorage:
    """
    In-memory job storage with thread-safety using asyncio.Lock.
    This implementation is designed to be easily replaceable with a Redis adapter later.
    """
    
    def __init__(self):
        self._jobs: Dict[UUID, Job] = {}
        self._lock = asyncio.Lock()
    
    async def create_job(self, items: List[dict]) -> Job:
        """
        Create a new job with the given items.
        
        Args:
            items: List of items to be processed
            
        Returns:
            Created Job instance
        """
        async with self._lock:
            job_id = uuid4()
            now = datetime.utcnow()
            
            job = Job(
                id=job_id,
                items=items,
                status=JobStatus.PENDING,
                created_at=now,
                updated_at=now,
                log="",
                progress=0
            )
            
            self._jobs[job_id] = job
            return job
    
    async def get_job(self, job_id: UUID) -> Optional[Job]:
        """
        Retrieve a job by its ID.
        
        Args:
            job_id: UUID of the job to retrieve
            
        Returns:
            Job instance if found, None otherwise
        """
        async with self._lock:
            return self._jobs.get(job_id)
    
    async def update_job_status(self, job_id: UUID, status: Optional[JobStatus] = None, 
                               log: Optional[str] = None, 
                               progress: Optional[int] = None) -> Optional[Job]:
        """
        Update job status and optionally log and progress.
        
        Args:
            job_id: UUID of the job to update
            status: Optional new job status (None to keep current status)
            log: Optional log message to append
            progress: Optional progress percentage (0-100)
            
        Returns:
            Updated Job instance if found, None otherwise
        """
        async with self._lock:
            job = self._jobs.get(job_id)
            if job is None:
                return None
            
            if status is not None:
                job.status = status
            job.updated_at = datetime.utcnow()
            
            if log is not None:
                if job.log:
                    job.log += f"\n{log}"
                else:
                    job.log = log
            
            if progress is not None:
                if not 0 <= progress <= 100:
                    raise ValueError("Progress must be between 0 and 100")
                job.progress = progress
            
            return job
    
    async def list_jobs(self) -> List[Job]:
        """
        Get all jobs in the storage.
        
        Returns:
            List of all Job instances
        """
        async with self._lock:
            return list(self._jobs.values())
    
    async def delete_job(self, job_id: UUID) -> bool:
        """
        Delete a job from storage.
        
        Args:
            job_id: UUID of the job to delete
            
        Returns:
            True if job was deleted, False if not found
        """
        async with self._lock:
            if job_id in self._jobs:
                del self._jobs[job_id]
                return True
            return False
    
    async def get_jobs_by_status(self, status: JobStatus) -> List[Job]:
        """
        Get all jobs with a specific status.
        
        Args:
            status: JobStatus to filter by
            
        Returns:
            List of Job instances with the specified status
        """
        async with self._lock:
            return [job for job in self._jobs.values() if job.status == status]


# Global storage instance
_job_storage = JobStorage()


# Helper functions for easy access
async def create_job(items: List[dict]) -> Job:
    """
    Create a new job with the given items.
    
    Args:
        items: List of items to be processed
        
    Returns:
        Created Job instance
    """
    return await _job_storage.create_job(items)


async def get_job(job_id: UUID) -> Optional[Job]:
    """
    Retrieve a job by its ID.
    
    Args:
        job_id: UUID of the job to retrieve
        
    Returns:
        Job instance if found, None otherwise
    """
    return await _job_storage.get_job(job_id)


async def update_job_status(job_id: UUID, status: Optional[JobStatus] = None, 
                           log: Optional[str] = None, 
                           progress: Optional[int] = None) -> Optional[Job]:
    """
    Update job status and optionally log and progress.
    
    Args:
        job_id: UUID of the job to update
        status: Optional new job status (None to keep current status)
        log: Optional log message to append
        progress: Optional progress percentage (0-100)
        
    Returns:
        Updated Job instance if found, None otherwise
    """
    return await _job_storage.update_job_status(job_id, status, log, progress)


async def list_jobs() -> List[Job]:
    """
    Get all jobs in the storage.
    
    Returns:
        List of all Job instances
    """
    return await _job_storage.list_jobs()


async def delete_job(job_id: UUID) -> bool:
    """
    Delete a job from storage.
    
    Args:
        job_id: UUID of the job to delete
        
    Returns:
        True if job was deleted, False if not found
    """
    return await _job_storage.delete_job(job_id)


async def get_jobs_by_status(status: JobStatus) -> List[Job]:
    """
    Get all jobs with a specific status.
    
    Args:
        status: JobStatus to filter by
        
    Returns:
        List of Job instances with the specified status
    """
    return await _job_storage.get_jobs_by_status(status)
