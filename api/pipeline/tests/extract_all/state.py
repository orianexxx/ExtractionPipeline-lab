#!/usr/bin/env python3
"""
State management for tracking processed files and job persistence.
"""
import asyncio
import json
import logging
from typing import Dict, Any, List, Optional, Set
from datetime import datetime, timedelta
from pathlib import Path
import aiofiles
import fcntl


class StateManager:
    """Manages state persistence for processed files and job tracking."""
    
    def __init__(self, config):
        """Initialize state manager with configuration."""
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # In-memory state
        self.processed_files = {}  # s3_key -> {job_id, timestamp, status, result}
        self.failed_files = {}     # s3_key -> {job_id, timestamp, error, retry_count}
        self.job_history = {}      # job_id -> {s3_key, timestamp, status, result}
        
        # State file paths
        self.state_file = self.config.state_file
        self.backup_file = self.state_file.with_suffix('.backup')
        
        # File locking for concurrent access
        self._lock = asyncio.Lock()
        
    async def load_state(self) -> bool:
        """
        Load state from persistent storage.
        
        Returns:
            True if state was loaded successfully, False otherwise
        """
        async with self._lock:
            try:
                if self.state_file.exists():
                    self.logger.info(f"Loading state from: {self.state_file}")
                    
                    async with aiofiles.open(self.state_file, 'r') as f:
                        state_data = json.loads(await f.read())
                    
                    # Load state components
                    self.processed_files = state_data.get('processed_files', {})
                    self.failed_files = state_data.get('failed_files', {})
                    self.job_history = state_data.get('job_history', {})
                    
                    self.logger.info(f"Loaded state: {len(self.processed_files)} processed files, "
                                   f"{len(self.failed_files)} failed files, "
                                   f"{len(self.job_history)} job records")
                    
                    # Validate and clean up old entries
                    await self._cleanup_old_entries()
                    
                    return True
                    
                else:
                    self.logger.info("No existing state file found, starting fresh")
                    return False
                    
            except Exception as e:
                self.logger.error(f"Error loading state: {e}")
                
                # Try backup file
                if self.backup_file.exists():
                    self.logger.info("Attempting to load from backup file")
                    try:
                        async with aiofiles.open(self.backup_file, 'r') as f:
                            state_data = json.loads(await f.read())
                        
                        self.processed_files = state_data.get('processed_files', {})
                        self.failed_files = state_data.get('failed_files', {})
                        self.job_history = state_data.get('job_history', {})
                        
                        self.logger.info("Successfully loaded from backup file")
                        return True
                        
                    except Exception as backup_error:
                        self.logger.error(f"Error loading from backup: {backup_error}")
                
                return False
    
    async def save_state(self) -> bool:
        """
        Save current state to persistent storage.
        
        Returns:
            True if state was saved successfully, False otherwise
        """
        async with self._lock:
            try:
                # Create backup first
                if self.state_file.exists():
                    await self._create_backup()
                
                # Prepare state data
                state_data = {
                    'processed_files': self.processed_files,
                    'failed_files': self.failed_files,
                    'job_history': self.job_history,
                    'last_updated': datetime.utcnow().isoformat(),
                    'version': '1.0'
                }
                
                # Write to temporary file first, then rename (atomic operation)
                temp_file = self.state_file.with_suffix('.tmp')
                
                async with aiofiles.open(temp_file, 'w') as f:
                    await f.write(json.dumps(state_data, indent=2, default=str))
                    await f.flush()
                
                # Atomic rename
                temp_file.rename(self.state_file)
                
                self.logger.debug("State saved successfully")
                return True
                
            except Exception as e:
                self.logger.error(f"Error saving state: {e}")
                return False
    
    async def reset_state(self) -> bool:
        """
        Reset state (clear all processed files and job history).
        
        Returns:
            True if reset was successful, False otherwise
        """
        async with self._lock:
            try:
                self.logger.info("Resetting state")
                
                # Create backup before reset
                if self.state_file.exists():
                    backup_name = f"{self.state_file.stem}_reset_backup_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
                    backup_path = self.state_file.parent / backup_name
                    
                    async with aiofiles.open(self.state_file, 'r') as src:
                        async with aiofiles.open(backup_path, 'w') as dst:
                            await dst.write(await src.read())
                    
                    self.logger.info(f"State backup created: {backup_path}")
                
                # Clear in-memory state
                self.processed_files.clear()
                self.failed_files.clear()
                self.job_history.clear()
                
                # Save empty state
                await self.save_state()
                
                self.logger.info("State reset complete")
                return True
                
            except Exception as e:
                self.logger.error(f"Error resetting state: {e}")
                return False
    
    async def mark_processed(self, s3_key: str, job_id: str, result: Optional[Dict[str, Any]] = None) -> bool:
        """
        Mark a file as successfully processed.
        
        Args:
            s3_key: S3 object key
            job_id: Job ID that processed the file
            result: Optional result data
        
        Returns:
            True if marked successfully, False otherwise
        """
        try:
            timestamp = datetime.utcnow().isoformat()
            
            # Add to processed files
            self.processed_files[s3_key] = {
                'job_id': job_id,
                'timestamp': timestamp,
                'status': 'completed',
                'result': result
            }
            
            # Add to job history
            self.job_history[job_id] = {
                's3_key': s3_key,
                'timestamp': timestamp,
                'status': 'completed',
                'result': result
            }
            
            # Remove from failed files if it was there
            if s3_key in self.failed_files:
                del self.failed_files[s3_key]
            
            # Save state
            await self.save_state()
            
            self.logger.info(f"Marked as processed: {s3_key} (job: {job_id})")
            return True
            
        except Exception as e:
            self.logger.error(f"Error marking file as processed: {e}")
            return False
    
    async def mark_failed(self, s3_key: str, job_id: str, error: str, retry_count: int = 0) -> bool:
        """
        Mark a file as failed to process.
        
        Args:
            s3_key: S3 object key
            job_id: Job ID that failed
            error: Error message
            retry_count: Number of retry attempts
        
        Returns:
            True if marked successfully, False otherwise
        """
        try:
            timestamp = datetime.utcnow().isoformat()
            
            # Add to failed files
            self.failed_files[s3_key] = {
                'job_id': job_id,
                'timestamp': timestamp,
                'error': error,
                'retry_count': retry_count
            }
            
            # Add to job history
            self.job_history[job_id] = {
                's3_key': s3_key,
                'timestamp': timestamp,
                'status': 'failed',
                'error': error
            }
            
            # Save state
            await self.save_state()
            
            self.logger.info(f"Marked as failed: {s3_key} (job: {job_id})")
            return True
            
        except Exception as e:
            self.logger.error(f"Error marking file as failed: {e}")
            return False
    
    async def get_processed_files(self) -> Set[str]:
        """
        Get set of processed file keys.
        
        Returns:
            Set of S3 keys that have been processed
        """
        return set(self.processed_files.keys())
    
    async def get_failed_files(self) -> Set[str]:
        """
        Get set of failed file keys.
        
        Returns:
            Set of S3 keys that failed processing
        """
        return set(self.failed_files.keys())
    
    async def get_file_status(self, s3_key: str) -> Optional[Dict[str, Any]]:
        """
        Get status information for a specific file.
        
        Args:
            s3_key: S3 object key
        
        Returns:
            Dictionary with file status or None if not found
        """
        if s3_key in self.processed_files:
            return {
                'status': 'processed',
                **self.processed_files[s3_key]
            }
        elif s3_key in self.failed_files:
            return {
                'status': 'failed',
                **self.failed_files[s3_key]
            }
        else:
            return None
    
    async def get_job_info(self, job_id: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a specific job.
        
        Args:
            job_id: Job ID
        
        Returns:
            Dictionary with job information or None if not found
        """
        return self.job_history.get(job_id)
    
    async def get_statistics(self) -> Dict[str, Any]:
        """
        Get processing statistics.
        
        Returns:
            Dictionary with processing statistics
        """
        total_processed = len(self.processed_files)
        total_failed = len(self.failed_files)
        total_jobs = len(self.job_history)
        
        # Calculate success rate
        success_rate = (total_processed / max(total_processed + total_failed, 1)) * 100
        
        # Get recent activity (last 24 hours)
        recent_cutoff = datetime.utcnow() - timedelta(hours=24)
        recent_processed = 0
        recent_failed = 0
        
        for file_info in self.processed_files.values():
            if datetime.fromisoformat(file_info['timestamp']) > recent_cutoff:
                recent_processed += 1
        
        for file_info in self.failed_files.values():
            if datetime.fromisoformat(file_info['timestamp']) > recent_cutoff:
                recent_failed += 1
        
        return {
            'total_processed': total_processed,
            'total_failed': total_failed,
            'total_jobs': total_jobs,
            'success_rate': success_rate,
            'recent_processed_24h': recent_processed,
            'recent_failed_24h': recent_failed,
            'state_file': str(self.state_file),
            'last_updated': datetime.utcnow().isoformat()
        }
    
    async def _create_backup(self) -> bool:
        """
        Create a backup of the current state file.
        
        Returns:
            True if backup created successfully, False otherwise
        """
        try:
            if self.state_file.exists():
                async with aiofiles.open(self.state_file, 'r') as src:
                    async with aiofiles.open(self.backup_file, 'w') as dst:
                        await dst.write(await src.read())
                return True
            return False
        except Exception as e:
            self.logger.error(f"Error creating backup: {e}")
            return False
    
    async def _cleanup_old_entries(self, max_age_days: int = 7) -> None:
        """
        Clean up old entries from state to prevent unbounded growth.
        
        Args:
            max_age_days: Maximum age in days for keeping entries
        """
        cutoff_time = datetime.utcnow() - timedelta(days=max_age_days)
        
        # Clean up old job history
        old_jobs = []
        for job_id, job_info in self.job_history.items():
            if datetime.fromisoformat(job_info['timestamp']) < cutoff_time:
                old_jobs.append(job_id)
        
        for job_id in old_jobs:
            del self.job_history[job_id]
        
        if old_jobs:
            self.logger.info(f"Cleaned up {len(old_jobs)} old job records")
    
    async def export_state(self, export_path: Path) -> bool:
        """
        Export current state to a file.
        
        Args:
            export_path: Path to export file
        
        Returns:
            True if export successful, False otherwise
        """
        try:
            export_data = {
                'processed_files': self.processed_files,
                'failed_files': self.failed_files,
                'job_history': self.job_history,
                'statistics': await self.get_statistics(),
                'export_timestamp': datetime.utcnow().isoformat()
            }
            
            async with aiofiles.open(export_path, 'w') as f:
                await f.write(json.dumps(export_data, indent=2, default=str))
            
            self.logger.info(f"State exported to: {export_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error exporting state: {e}")
            return False
