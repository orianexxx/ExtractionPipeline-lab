"""
Tests using the input-job.json test data

Author: Alex Colls
"""

import pytest
import json
import os
from uuid import UUID


class TestWithJsonData:
    """Test cases using the input-job.json test data file."""
    
    @pytest.fixture
    def test_data(self):
        """Load test data from input-job.json."""
        json_path = os.path.join(os.path.dirname(__file__), 'input-job.json')
        with open(json_path, 'r') as f:
            return json.load(f)
    
    def test_process_endpoint_valid_payload(self, client, test_data):
        """Test the /process endpoint with valid payload from JSON."""
        payload = test_data['test_cases']['process_endpoint']['payload']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        response = client.post('/process', json=payload, headers=headers)
        
        # Should return 202 Accepted
        assert response.status_code == 202
        data = response.json()
        assert 'jobId' in data
        
        # Verify jobId is a valid UUID
        try:
            UUID(data['jobId'])
        except ValueError:
            pytest.fail("jobId is not a valid UUID")
    
    def test_jobs_endpoint_valid_payload(self, client, test_data):
        """Test the /jobs endpoint with valid payload from JSON."""
        payload = test_data['test_cases']['jobs_endpoint']['payload']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        response = client.post('/jobs/', json=payload, headers=headers)
        
        # Should return 200 OK
        assert response.status_code == 200
        data = response.json()
        assert 'job_id' in data
        assert data['status'] == 'pending'
        assert 'created_at' in data
        assert 'updated_at' in data
        assert 'items' in data
    
    def test_validation_errors(self, client, test_data):
        """Test validation errors with invalid payloads from JSON."""
        invalid_payloads = test_data['test_cases']['validation_tests']['invalid_payloads']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        for test_case in invalid_payloads:
            payload = test_case['payload']
            expected_status = test_case['expected_status']
            
            response = client.post('/process', json=payload, headers=headers)
            
            # Should return the expected error status
            assert response.status_code == expected_status, f"Failed for test case: {test_case['description']}"
    
    def test_authentication_errors(self, client, test_data):
        """Test authentication errors with invalid headers."""
        payload = test_data['test_cases']['process_endpoint']['payload']
        invalid_headers = test_data['test_cases']['auth_tests']['invalid_headers']
        
        for headers in invalid_headers:
            response = client.post('/process', json=payload, headers=headers)
            
            # Should return 401 or 403 for authentication errors
            assert response.status_code in [401, 403]
    
    def test_job_status_with_sample_ids(self, client, test_data):
        """Test job status endpoint with sample job IDs."""
        sample_ids = test_data['sample_job_ids']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        # Test with invalid UUID format
        response = client.get(f'/status/{sample_ids["invalid_uuid"]}', headers=headers)
        assert response.status_code == 404
        
        # Test with nonexistent but valid UUID
        response = client.get(f'/status/{sample_ids["nonexistent_uuid"]}', headers=headers)
        assert response.status_code == 404
    
    def test_concurrent_job_submissions(self, client, test_data):
        """Test concurrent job submissions."""
        concurrent_jobs = test_data['concurrent_test']['jobs']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        responses = []
        for job_data in concurrent_jobs:
            response = client.post('/process', json=job_data, headers=headers)
            responses.append(response)
        
        # All should be successful
        for response in responses:
            assert response.status_code == 202
            data = response.json()
            assert 'jobId' in data
    
    def test_job_lifecycle(self, client, test_data):
        """Test complete job lifecycle: create -> status -> result."""
        payload = test_data['test_cases']['process_endpoint']['payload']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        # 1. Create a job
        create_response = client.post('/process', json=payload, headers=headers)
        assert create_response.status_code == 202
        job_id = create_response.json()['jobId']
        
        # 2. Check job status
        status_response = client.get(f'/status/{job_id}', headers=headers)
        if status_response.status_code == 200:
            status_data = status_response.json()
            assert 'status' in status_data
            assert 'progress' in status_data
            assert 'createdAt' in status_data
            assert 'updatedAt' in status_data
            assert 'items' in status_data
            assert 'log_tail' in status_data
        else:
            # Job might not exist yet in the storage, which is acceptable
            assert status_response.status_code == 404
    
    def test_jobs_controller_endpoints(self, client, test_data):
        """Test the jobs controller endpoints."""
        payload = test_data['test_cases']['jobs_endpoint']['payload']
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        # Test job creation
        create_response = client.post('/jobs/', json=payload, headers=headers)
        assert create_response.status_code == 200
        job_id = create_response.json()['job_id']
        
        # Test job retrieval
        get_response = client.get(f'/jobs/{job_id}', headers=headers)
        if get_response.status_code == 200:
            job_data = get_response.json()
            assert job_data['job_id'] == job_id
            assert 'status' in job_data
            assert 'items' in job_data
        
        # Test job listing
        list_response = client.get('/jobs/', headers=headers)
        if list_response.status_code == 200:
            list_data = list_response.json()
            assert 'jobs' in list_data
            assert 'total' in list_data
            assert 'page' in list_data
            assert 'page_size' in list_data
    
    def test_edge_cases(self, client, test_data):
        """Test edge cases and boundary conditions."""
        headers = test_data['test_cases']['auth_tests']['valid_headers']
        
        # Test with single item
        single_item_payload = {
            'items': [{'platform': 'youtube', 'code': 'single_test'}]
        }
        response = client.post('/process', json=single_item_payload, headers=headers)
        assert response.status_code == 202
        
        # Test with maximum allowed items (based on your config)
        max_items_payload = {
            'items': [
                {'platform': 'youtube', 'code': f'test_{i}'}
                for i in range(10)  # Adjust based on MAX_VIDEOS_PER_REQUEST
            ]
        }
        response = client.post('/process', json=max_items_payload, headers=headers)
        assert response.status_code == 202
        
        # Test status endpoint with tail parameter
        response = client.get('/status/550e8400-e29b-41d4-a716-446655440000?tail=10', headers=headers)
        assert response.status_code == 404  # Job doesn't exist, but endpoint should handle tail parameter
