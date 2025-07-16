#!/usr/bin/env python3
"""
Configuration loader with environment variables and defaults.
"""
import os
import logging
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv


class Config:
    """Configuration management with .env file support and CLI overrides."""
    
    def __init__(self, env_file: Optional[str] = None, **overrides):
        """Initialize configuration with defaults and overrides."""
        # Load .env file
        if env_file:
            env_path = Path(env_file)
        else:
            # Default to ../../../.env relative to this file
            env_path = Path(__file__).parent / "../../../.env"
        
        if env_path.exists():
            load_dotenv(env_path)
        
        # AWS Configuration
        self.aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
        self.aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
        self.aws_region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
        self.s3_bucket = os.getenv('S3_BUCKET')
        self.s3_prefix = os.getenv('S3_PREFIX', '')
        
        # Qdrant Configuration
        self.qdrant_url = os.getenv('QDRANT_URL', 'http://localhost:6333')
        self.qdrant_api_key = os.getenv('QDRANT_API_KEY')
        self.qdrant_collection = os.getenv('QDRANT_COLLECTION', 'documents')
        
        # API Configuration
        self.api_url = os.getenv('API_URL', 'http://localhost:8000')
        self.api_key = os.getenv('API_KEY')
        
        # Processing Configuration
        self.limit = overrides.get('limit') or int(os.getenv('LIMIT', '0')) or None
        self.interval = overrides.get('interval') or int(os.getenv('INTERVAL', '10'))
        self.timeout = overrides.get('timeout') or int(os.getenv('TIMEOUT', '300'))
        
        # Logging Configuration
        log_level = overrides.get('log_level') or os.getenv('LOG_LEVEL', 'INFO')
        self.log_level = getattr(logging, log_level.upper())
        
        # Directory paths (absolute)
        self.base_dir = Path(__file__).parent.absolute()
        self.requests_dir = self.base_dir / 'requests'
        self.responses_dir = self.base_dir / 'responses'
        self.logs_dir = self.base_dir / 'logs'
        self.state_file = self.base_dir / 'state.json'
        
        # Ensure directories exist
        self.requests_dir.mkdir(exist_ok=True)
        self.responses_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        
        # Configure logging
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging configuration."""
        log_file = self.logs_dir / 'extract_all.log'
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Setup file handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        
        # Setup console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        
        # Configure root logger
        logging.basicConfig(
            level=self.log_level,
            handlers=[file_handler, console_handler],
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    def validate(self):
        """Validate required configuration."""
        required_vars = {
            'AWS_ACCESS_KEY_ID': self.aws_access_key_id,
            'AWS_SECRET_ACCESS_KEY': self.aws_secret_access_key,
            'S3_BUCKET': self.s3_bucket,
            'API_URL': self.api_url,
        }
        
        missing_vars = [var for var, value in required_vars.items() if not value]
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    def __str__(self):
        """String representation of configuration (hiding sensitive values)."""
        return f"""Config:
  AWS Region: {self.aws_region}
  S3 Bucket: {self.s3_bucket}
  S3 Prefix: {self.s3_prefix}
  Qdrant URL: {self.qdrant_url}
  Qdrant Collection: {self.qdrant_collection}
  API URL: {self.api_url}
  Limit: {self.limit}
  Interval: {self.interval}s
  Timeout: {self.timeout}s
  Log Level: {logging.getLevelName(self.log_level)}
  Base Dir: {self.base_dir}
"""
