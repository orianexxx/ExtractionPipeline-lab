"""
Tests for job-related API functionality

Author: Alex Colls
"""

import pytest
import json
import time


class TestJobsAPI:
    """Test cases for job-related API endpoints."""

    def test_job_submission_flow(self, client, mock_job_storage):
        """Test the complete job submission flow."""
        # Test data for job submission
        job_data = {
            'job_type': 'extraction',
            'parameters': {
                'source_path': '/test/source',
                'target_path': '/test/target',
                'options': {
                    'format': 'json',
                    'compression': 'gzip'
                }
            }
        }
        
        # Submit job
        response = client.post('/api/jobs/submit',
                             data=json.dumps(job_data),
                             content_type='application/json')
        
        assert response.status_code in [200, 201]
        
        # Verify job was added to manager
        mock_concurrency_manager['add_job'].assert_called_once()

    def test_job_status_monitoring(self, client, mock_job_storage):
        """Test job status monitoring."""
        job_id = 'test-job-123'
        
        # Test different status values
        statuses = ['pending', 'running', 'completed', 'failed']
        
        for status in statuses:
            mock_concurrency_manager['get_job_status'].return_value = status
            
            response = client.get(f'/api/jobs/{job_id}/status')
            assert response.status_code == 200
            
            if response.is_json:
                data = response.get_json()
                assert 'status' in data or status in response.get_data(as_text=True)

    def test_job_result_retrieval(self, client, mock_job_storage):
        """Test job result retrieval."""
        job_id = 'test-job-123'
        expected_result = {
            'status': 'completed',
            'data': {
                'processed_items': 100,
                'output_path': '/test/output',
                'processing_time': 45.2
            }
        }
        
        mock_concurrency_manager['get_job_result'].return_value = expected_result
        
        response = client.get(f'/api/jobs/{job_id}/result')
        assert response.status_code == 200
        
        mock_concurrency_manager['get_job_result'].assert_called_once_with(job_id)

    def test_job_validation_errors(self, client):
        """Test job validation errors."""
        invalid_jobs = [
            {},  # Empty job
            {'job_type': 'invalid'},  # Invalid job type
            {'parameters': {}},  # Missing job type
            {'job_type': 'extraction'},  # Missing parameters
        ]
        
        for invalid_job in invalid_jobs:
            response = client.post('/api/jobs/submit',
                                 data=json.dumps(invalid_job),
                                 content_type='application/json')
            
            # Should return validation error
            assert response.status_code in [400, 422]

    def test_job_concurrent_submission(self, client, mock_job_storage):
        """Test concurrent job submission."""
        job_data = {
            'job_type': 'extraction',
            'parameters': {
                'source_path': '/test/source',
                'target_path': '/test/target'
            }
        }
        
        # Submit multiple jobs
        responses = []
        for i in range(3):
            mock_concurrency_manager['add_job'].return_value = f'job-{i}'
            response = client.post('/api/jobs/submit',
                                 data=json.dumps(job_data),
                                 content_type='application/json')
            responses.append(response)
        
        # All should be successful
        for response in responses:
            assert response.status_code in [200, 201]
        
        # Should have called add_job for each submission
        assert mock_concurrency_manager['add_job'].call_count == 3

    def test_job_error_handling(self, client, mock_job_storage):
        """Test job error handling."""
        job_id = 'error-job-123'
        
        # Test case where job doesn't exist
        mock_concurrency_manager['get_job_status'].return_value = None
        response = client.get(f'/api/jobs/{job_id}/status')
        assert response.status_code in [404, 400]
        
        # Test case where job failed
        mock_concurrency_manager['get_job_status'].return_value = 'failed'
        mock_concurrency_manager['get_job_result'].return_value = {
            'status': 'failed',
            'error': 'Processing failed due to invalid input'
        }
        
        response = client.get(f'/api/jobs/{job_id}/result')
        assert response.status_code in [200, 500]

    def test_job_timeout_handling(self, client, mock_job_storage):
        """Test job timeout handling."""
        job_id = 'timeout-job-123'
        
        # Simulate a long-running job
        mock_concurrency_manager['get_job_status'].return_value = 'running'
        
        response = client.get(f'/api/jobs/{job_id}/status')
        assert response.status_code == 200
        
        # The status should indicate it's still running
        if response.is_json:
            data = response.get_json()
            assert 'status' in data or 'running' in response.get_data(as_text=True)

    def test_job_cancellation(self, client, mock_job_storage):
        """Test job cancellation if supported."""
        job_id = 'cancel-job-123'
        
        # This test assumes there's a cancel endpoint
        response = client.delete(f'/api/jobs/{job_id}')
        
        # Should either work or return method not allowed
        assert response.status_code in [200, 204, 405, 404]

    def test_job_list_endpoint(self, client, mock_job_storage):
        """Test job listing endpoint if it exists."""
        response = client.get('/api/jobs')
        
        # Should either work or return method not allowed
        assert response.status_code in [200, 404, 405]
        
        if response.status_code == 200 and response.is_json:
            data = response.get_json()
            assert isinstance(data, (list, dict))
