"""
Tests for API controllers

Author: Alex Colls
"""

import pytest
import json


class TestJobsController:
    """Test cases for the jobs controller."""

    def test_jobs_controller_import(self):
        """Test that the jobs controller can be imported."""
        from src.api.controllers.jobs import jobs_bp
        assert jobs_bp is not None

    def test_submit_job_endpoint(self, client, mock_job_storage):
        """Test the submit job endpoint."""
        # Mock request data
        test_data = {
            'job_type': 'extraction',
            'parameters': {
                'source': 'test_source',
                'target': 'test_target'
            }
        }
        
        response = client.post('/api/jobs/submit', 
                             data=json.dumps(test_data),
                             content_type='application/json')
        
        # Check that the response is successful
        assert response.status_code in [200, 201]
        
        # Verify the mock was called
        mock_concurrency_manager['add_job'].assert_called_once()

    def test_get_job_status_endpoint(self, client, mock_job_storage):
        """Test the get job status endpoint."""
        job_id = 'test-job-id'
        
        response = client.get(f'/api/jobs/{job_id}/status')
        
        # Check that the response is successful
        assert response.status_code == 200
        
        # Verify the mock was called
        mock_concurrency_manager['get_job_status'].assert_called_once_with(job_id)

    def test_get_job_result_endpoint(self, client, mock_job_storage):
        """Test the get job result endpoint."""
        job_id = 'test-job-id'
        
        response = client.get(f'/api/jobs/{job_id}/result')
        
        # Check that the response is successful
        assert response.status_code == 200
        
        # Verify the mock was called
        mock_concurrency_manager['get_job_result'].assert_called_once_with(job_id)

    def test_invalid_job_id(self, client, mock_job_storage):
        """Test handling of invalid job ID."""
        # Mock the concurrency manager to return None for invalid job
        mock_concurrency_manager['get_job_status'].return_value = None
        
        response = client.get('/api/jobs/invalid-id/status')
        
        # Should handle the case appropriately
        assert response.status_code in [404, 400]

    def test_malformed_json_request(self, client, mock_job_storage):
        """Test handling of malformed JSON in request."""
        response = client.post('/api/jobs/submit',
                             data='invalid json',
                             content_type='application/json')
        
        # Should return bad request
        assert response.status_code == 400
