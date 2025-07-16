#!/usr/bin/env python3
"""
API client for /process and /status endpoints wrapper.
"""
import asyncio
import logging
import json
from typing import Dict, Any, Optional
from pathlib import Path
from datetime import datetime
import aiohttp
import aiofiles


class APIClient:
    """API client for process and status endpoints."""
    
    def __init__(self, config):
        """Initialize API client with configuration."""
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # Prepare headers for API requests
        self.headers = {'Content-Type': 'application/json'}
        if config.api_key:
            self.headers['Authorization'] = f'Bearer {config.api_key}'
    
    async def submit_job(self, s3_key: str, metadata: Optional[Dict[str, Any]] = None) -> str:
        """
        Submit a processing job to the /process endpoint.
        
        Args:
            s3_key: S3 object key to process
            metadata: Optional metadata to include with the job
        
        Returns:
            Job ID string
        """
        try:
            self.logger.info(f"Submitting job for: {s3_key}")
            
            # Prepare job payload
            job_payload = {
                "s3_key": s3_key,
                "timestamp": datetime.utcnow().isoformat(),
                "metadata": metadata or {}
            }
            
            # Save request to file
            await self._save_request(s3_key, job_payload)
            
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/process"
                async with session.post(url, 
                                      headers=self.headers,
                                      json=job_payload,
                                      timeout=aiohttp.ClientTimeout(total=self.config.timeout)) as response:
                    
                    response_data = await response.json()
                    
                    if response.status == 200 or response.status == 202:
                        job_id = response_data.get('job_id')
                        if not job_id:
                            raise Exception("No job_id returned from /process endpoint")
                        
                        self.logger.info(f"Job submitted successfully: {job_id}")
                        
                        # Save response to file
                        await self._save_response(s3_key, 'process', response_data)
                        
                        return job_id
                    else:
                        error_msg = response_data.get('error', f'HTTP {response.status}')
                        raise Exception(f"Job submission failed: {error_msg}")
                        
        except asyncio.TimeoutError:
            self.logger.error(f"Timeout submitting job for {s3_key}")
            raise
        except aiohttp.ClientError as e:
            self.logger.error(f"Network error submitting job for {s3_key}: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error submitting job for {s3_key}: {e}")
            raise
    
    async def get_job_status(self, job_id: str) -> Dict[str, Any]:
        """
        Get the status of a job from the /status endpoint.
        
        Args:
            job_id: Job ID to check status for
        
        Returns:
            Dictionary with job status information
        """
        try:
            self.logger.debug(f"Checking status for job: {job_id}")
            
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/status/{job_id}"
                async with session.get(url, 
                                     headers=self.headers,
                                     timeout=aiohttp.ClientTimeout(total=30)) as response:
                    
                    response_data = await response.json()
                    
                    if response.status == 200:
                        # Save response to file
                        await self._save_response(job_id, 'status', response_data)
                        return response_data
                    else:
                        error_msg = response_data.get('error', f'HTTP {response.status}')
                        raise Exception(f"Status check failed: {error_msg}")
                        
        except asyncio.TimeoutError:
            self.logger.error(f"Timeout checking status for job {job_id}")
            raise
        except aiohttp.ClientError as e:
            self.logger.error(f"Network error checking status for job {job_id}: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error checking status for job {job_id}: {e}")
            raise
    
    async def cancel_job(self, job_id: str) -> bool:
        """
        Cancel a job (if the API supports it).
        
        Args:
            job_id: Job ID to cancel
        
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info(f"Canceling job: {job_id}")
            
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/cancel/{job_id}"
                async with session.post(url, 
                                      headers=self.headers,
                                      timeout=aiohttp.ClientTimeout(total=30)) as response:
                    
                    if response.status == 200:
                        self.logger.info(f"Job {job_id} canceled successfully")
                        return True
                    else:
                        response_data = await response.json()
                        error_msg = response_data.get('error', f'HTTP {response.status}')
                        self.logger.error(f"Failed to cancel job {job_id}: {error_msg}")
                        return False
                        
        except Exception as e:
            self.logger.error(f"Error canceling job {job_id}: {e}")
            return False
    
    async def get_job_result(self, job_id: str) -> Dict[str, Any]:
        """
        Get the result of a completed job.
        
        Args:
            job_id: Job ID to get result for
        
        Returns:
            Dictionary with job result
        """
        try:
            self.logger.info(f"Getting result for job: {job_id}")
            
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/result/{job_id}"
                async with session.get(url, 
                                     headers=self.headers,
                                     timeout=aiohttp.ClientTimeout(total=60)) as response:
                    
                    response_data = await response.json()
                    
                    if response.status == 200:
                        # Save response to file
                        await self._save_response(job_id, 'result', response_data)
                        return response_data
                    else:
                        error_msg = response_data.get('error', f'HTTP {response.status}')
                        raise Exception(f"Failed to get result: {error_msg}")
                        
        except Exception as e:
            self.logger.error(f"Error getting result for job {job_id}: {e}")
            raise
    
    async def health_check(self) -> bool:
        """
        Check if the API is healthy and reachable.
        
        Returns:
            True if healthy, False otherwise
        """
        try:
            self.logger.info(f"Checking API health: {self.config.api_url}")
            
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/health"
                async with session.get(url, 
                                     headers=self.headers,
                                     timeout=aiohttp.ClientTimeout(total=10)) as response:
                    
                    if response.status == 200:
                        self.logger.info("API health check passed")
                        return True
                    else:
                        self.logger.error(f"API health check failed: {response.status}")
                        return False
                        
        except Exception as e:
            self.logger.error(f"API health check error: {e}")
            return False
    
    async def _save_request(self, identifier: str, payload: Dict[str, Any]):
        """Save request payload to file."""
        try:
            timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
            filename = f"{timestamp}_{identifier.replace('/', '_')}_request.json"
            filepath = self.config.requests_dir / filename
            
            async with aiofiles.open(filepath, 'w') as f:
                await f.write(json.dumps(payload, indent=2, default=str))
                
        except Exception as e:
            self.logger.error(f"Error saving request: {e}")
    
    async def _save_response(self, identifier: str, endpoint: str, response_data: Dict[str, Any]):
        """Save response data to file."""
        try:
            timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
            filename = f"{timestamp}_{identifier.replace('/', '_')}_{endpoint}_response.json"
            filepath = self.config.responses_dir / filename
            
            async with aiofiles.open(filepath, 'w') as f:
                await f.write(json.dumps(response_data, indent=2, default=str))
                
        except Exception as e:
            self.logger.error(f"Error saving response: {e}")
    
    async def get_api_info(self) -> Dict[str, Any]:
        """
        Get API information and available endpoints.
        
        Returns:
            Dictionary with API information
        """
        try:
            async with aiohttp.ClientSession() as session:
                url = f"{self.config.api_url}/info"
                async with session.get(url, 
                                     headers=self.headers,
                                     timeout=aiohttp.ClientTimeout(total=10)) as response:
                    
                    if response.status == 200:
                        response_data = await response.json()
                        return response_data
                    else:
                        return {"error": f"HTTP {response.status}"}
                        
        except Exception as e:
            self.logger.error(f"Error getting API info: {e}")
            return {"error": str(e)}
