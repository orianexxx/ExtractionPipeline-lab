#!/usr/bin/env python3
"""
Main entrypoint for the extraction pipeline test suite.
"""
import asyncio
import argparse
import sys
from pathlib import Path

from config import Config
from s3_utils import S3Utils
from qdrant_utils import QdrantUtils
from api_client import APIClient
from job_monitor import JobMonitor
from state import StateManager


async def main():
    """Main async entrypoint."""
    parser = argparse.ArgumentParser(description='Extract all pipeline test runner')
    parser.add_argument('--resume', action='store_true', help='Resume from last checkpoint')
    parser.add_argument('--limit', type=int, help='Limit number of files to process')
    parser.add_argument('--interval', type=int, help='Polling interval in seconds')
    parser.add_argument('--timeout', type=int, help='Timeout in seconds')
    parser.add_argument('--log-level', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'], 
                       help='Logging level')
    parser.add_argument('--env-file', help='Path to .env file')
    
    args = parser.parse_args()
    
    # Load configuration
    config = Config(
        env_file=args.env_file,
        limit=args.limit,
        interval=args.interval,
        timeout=args.timeout,
        log_level=args.log_level
    )
    
    # Initialize components
    s3_utils = S3Utils(config)
    qdrant_utils = QdrantUtils(config)
    api_client = APIClient(config.timeout)
    state_manager = StateManager(config)
    job_monitor = JobMonitor(config, api_client, state_manager)
    
    try:
        # Check prerequisites
        # await qdrant_utils.check_connection()  # Skip for now
        # await s3_utils.check_connection()  # Skip for now
        
        # Load or initialize state
        if args.resume:
            await state_manager.load_state()
        else:
            await state_manager.reset_state()
        
        # Get list of files to process
        files_to_process = await s3_utils.list_files()
        processed_files = await state_manager.get_processed_files()
        
        # Filter out already processed files
        remaining_files = [f for f in files_to_process if f not in processed_files]
        
        if config.limit:
            remaining_files = remaining_files[:config.limit]
        
        print(f"Found {len(remaining_files)} files to process")
        
        # Process files
        for file_path in remaining_files:
            try:
                print(f"Processing: {file_path}")
                job_id = await api_client.submit_job(file_path)
                result = await job_monitor.monitor_job(job_id)
                
                if result['status'] == 'completed':
                    await state_manager.mark_processed(file_path, job_id)
                    print(f"✓ Completed: {file_path}")
                else:
                    print(f"✗ Failed: {file_path} - {result.get('error', 'Unknown error')}")
                    
            except Exception as e:
                print(f"✗ Error processing {file_path}: {e}")
                
        print("Processing complete!")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    asyncio.run(main())
