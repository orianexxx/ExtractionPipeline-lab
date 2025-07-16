"""
Pytest configuration and fixtures for API tests

Author: Alex Colls
"""

import pytest
import asyncio
import os
import sys
from unittest.mock import patch, MagicMock

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from fastapi.testclient import TestClient
from src.api.app import app as main_app
from src.core.models.job import JobStorage


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    return TestClient(main_app)


@pytest.fixture(scope='session')
def event_loop(request):
    """Create an event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_job_storage():
    """Mock the JobStorage for testing."""
    with patch('src.core.models.job._job_storage') as mock_storage:
        mock_storage.create_job = MagicMock()
        mock_storage.get_job = MagicMock()
        mock_storage.update_job_status = MagicMock()
        mock_storage.list_jobs = MagicMock()
        mock_storage.delete_job = MagicMock()
        yield mock_storage


@pytest.fixture(autouse=True)
def setup_test_env():
    """Set up test environment variables."""
    original_env = os.environ.copy()
    
    # Set test environment variables
    os.environ['TESTING'] = 'true'
    os.environ['LOG_LEVEL'] = 'DEBUG'
    os.environ['API_KEY'] = 'test-api-key'
    
    yield
    
    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)
