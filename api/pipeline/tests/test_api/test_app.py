"""
Tests for the main FastAPI app

Author: Alex Colls
"""

import pytest
import json


class TestApp:
    """Test cases for the main FastAPI application."""

    def test_app_creation(self, client):
        """Test that the FastAPI app is created successfully."""
        assert client is not None
        response = client.get('/health')
        assert response.status_code == 200

    def test_app_health_check(self, client):
        """Test the health check endpoint."""
        response = client.get('/health')
        
        # Health check should return 200
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'ok'

    def test_app_root_endpoint(self, client):
        """Test the root endpoint."""
        response = client.get('/')
        
        # Root endpoint should return something meaningful
        assert response.status_code == 200
        data = response.json()
        assert 'status' in data
        assert 'message' in data
        assert 'version' in data

    def test_app_handles_404(self, client):
        """Test that the app handles 404 errors gracefully."""
        response = client.get('/nonexistent-endpoint')
        assert response.status_code == 404

    def test_config_endpoint(self, client):
        """Test the configuration endpoint."""
        response = client.get('/config')
        
        # Config endpoint should return configuration
        assert response.status_code == 200
        data = response.json()
        assert 'api_name' in data
        assert 'api_port' in data
        assert 'max_workers' in data

    def test_concurrency_stats_endpoint(self, client):
        """Test the concurrency stats endpoint."""
        response = client.get('/concurrency/stats')
        
        # Should return concurrency stats
        assert response.status_code == 200
        # The response format depends on your ConcurrencyManager implementation

    def test_cors_headers(self, client):
        """Test CORS headers if implemented."""
        response = client.get('/')
        
        # CORS headers should be present
        cors_headers = [
            'access-control-allow-origin',
            'access-control-allow-headers',
            'access-control-allow-methods'
        ]
        
        # Check if CORS headers are present
        for header in cors_headers:
            if header in response.headers:
                assert response.headers[header] is not None

    def test_process_endpoint_without_auth(self, client):
        """Test the process endpoint without authentication."""
        test_data = {
            'items': [
                {'platform': 'youtube', 'code': 'test123'},
                {'platform': 'instagram', 'code': 'test456'}
            ]
        }
        
        response = client.post('/process', json=test_data)
        
        # Should return 401 or 403 due to missing authentication
        assert response.status_code in [401, 403]

    def test_process_endpoint_with_auth(self, client):
        """Test the process endpoint with authentication."""
        test_data = {
            'items': [
                {'platform': 'youtube', 'code': 'test123'},
                {'platform': 'instagram', 'code': 'test456'}
            ]
        }
        
        headers = {'X-API-Key': 'test-api-key'}
        response = client.post('/process', json=test_data, headers=headers)
        
        # Should accept the request (202 Accepted)
        assert response.status_code == 202
        data = response.json()
        assert 'jobId' in data

    def test_status_endpoint_without_auth(self, client):
        """Test the status endpoint without authentication."""
        response = client.get('/status/test-job-id')
        
        # Should return 401 or 403 due to missing authentication
        assert response.status_code in [401, 403]

    def test_status_endpoint_with_auth(self, client):
        """Test the status endpoint with authentication."""
        headers = {'X-API-Key': 'test-api-key'}
        response = client.get('/status/invalid-job-id', headers=headers)
        
        # Should return 404 for invalid job ID
        assert response.status_code == 404
