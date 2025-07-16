#!/usr/bin/env python3
"""
S3 utilities for listing files and checking connectivity.
"""
import asyncio
import logging
from typing import List, Optional
import boto3
from botocore.exceptions import ClientError, NoCredentialsError
from concurrent.futures import ThreadPoolExecutor


class S3Utils:
    """S3 utilities for file listing and connectivity checks."""
    
    def __init__(self, config):
        """Initialize S3 client with configuration."""
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # Initialize boto3 client
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=config.aws_access_key_id,
            aws_secret_access_key=config.aws_secret_access_key,
            region_name=config.aws_region
        )
        
        # Thread pool for async operations
        self.executor = ThreadPoolExecutor(max_workers=4)
    
    async def check_connection(self) -> bool:
        """Check S3 connectivity and bucket access."""
        try:
            self.logger.info(f"Checking S3 connection to bucket: {self.config.s3_bucket}")
            
            # Run in thread pool to avoid blocking
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor,
                self._check_bucket_access
            )
            
            self.logger.info("S3 connection successful")
            return True
            
        except NoCredentialsError:
            self.logger.error("AWS credentials not found")
            raise
        except ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'NoSuchBucket':
                self.logger.error(f"Bucket {self.config.s3_bucket} does not exist")
            elif error_code == 'AccessDenied':
                self.logger.error(f"Access denied to bucket {self.config.s3_bucket}")
            else:
                self.logger.error(f"S3 error: {error_code} - {e.response['Error']['Message']}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error checking S3 connection: {e}")
            raise
    
    def _check_bucket_access(self):
        """Synchronous bucket access check."""
        response = self.s3_client.head_bucket(Bucket=self.config.s3_bucket)
        return response
    
    async def list_files(self, file_types: Optional[List[str]] = None) -> List[str]:
        """
        List files in the S3 bucket with optional filtering by file types.
        
        Args:
            file_types: List of file extensions to filter by (e.g., ['.pdf', '.txt'])
        
        Returns:
            List of S3 object keys
        """
        if file_types is None:
            file_types = ['.pdf', '.txt', '.doc', '.docx']
        
        try:
            self.logger.info(f"Listing files from s3://{self.config.s3_bucket}/{self.config.s3_prefix}")
            
            # Run in thread pool
            loop = asyncio.get_event_loop()
            files = await loop.run_in_executor(
                self.executor,
                self._list_files_sync,
                file_types
            )
            
            self.logger.info(f"Found {len(files)} files")
            return files
            
        except Exception as e:
            self.logger.error(f"Error listing files: {e}")
            raise
    
    def _list_files_sync(self, file_types: List[str]) -> List[str]:
        """Synchronous file listing."""
        files = []
        paginator = self.s3_client.get_paginator('list_objects_v2')
        
        page_iterator = paginator.paginate(
            Bucket=self.config.s3_bucket,
            Prefix=self.config.s3_prefix
        )
        
        for page in page_iterator:
            if 'Contents' in page:
                for obj in page['Contents']:
                    key = obj['Key']
                    
                    # Filter by file type if specified
                    if file_types:
                        if any(key.lower().endswith(ext.lower()) for ext in file_types):
                            files.append(key)
                    else:
                        files.append(key)
        
        return files
    
    async def get_file_info(self, key: str) -> dict:
        """
        Get metadata for a specific S3 object.
        
        Args:
            key: S3 object key
        
        Returns:
            Dictionary with file metadata
        """
        try:
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                self.executor,
                self._get_file_info_sync,
                key
            )
            
            return {
                'key': key,
                'size': response['ContentLength'],
                'last_modified': response['LastModified'],
                'etag': response['ETag'],
                'content_type': response.get('ContentType', 'application/octet-stream')
            }
            
        except Exception as e:
            self.logger.error(f"Error getting file info for {key}: {e}")
            raise
    
    def _get_file_info_sync(self, key: str):
        """Synchronous file info retrieval."""
        return self.s3_client.head_object(Bucket=self.config.s3_bucket, Key=key)
    
    async def download_file(self, key: str, local_path: str) -> bool:
        """
        Download a file from S3 to local path.
        
        Args:
            key: S3 object key
            local_path: Local file path to save to
        
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info(f"Downloading {key} to {local_path}")
            
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor,
                self._download_file_sync,
                key,
                local_path
            )
            
            self.logger.info(f"Successfully downloaded {key}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error downloading {key}: {e}")
            return False
    
    def _download_file_sync(self, key: str, local_path: str):
        """Synchronous file download."""
        self.s3_client.download_file(
            self.config.s3_bucket,
            key,
            local_path
        )
    
    async def close(self):
        """Clean up resources."""
        self.executor.shutdown(wait=True)
