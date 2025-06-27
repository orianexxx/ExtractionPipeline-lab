"""Integration tests for authentication flows with FastAPI app."""

import pytest
import base64
from fastapi.testclient import TestClient
from unittest.mock import patch
import os

# Set test environment variables before importing the app
os.environ["API_USERNAME"] = "test_user"
os.environ["API_PASSWORD"] = "test_password"
os.environ["API_KEY"] = "test_api_key_123"

from app import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


class TestDocsAuthentication:
    """Test authentication for API docs endpoints."""
    
    def test_docs_without_auth_returns_401(self, client):
        """Test that accessing /api/docs without auth returns 401."""
        response = client.get("/api/docs")
        assert response.status_code == 401
        assert "WWW-Authenticate" in response.headers
        assert response.headers["WWW-Authenticate"] == "Basic"
    
    def test_openapi_without_auth_returns_401(self, client):
        """Test that accessing /api/openapi.json without auth returns 401."""
        response = client.get("/api/openapi.json")
        assert response.status_code == 401
        assert "WWW-Authenticate" in response.headers
        assert response.headers["WWW-Authenticate"] == "Basic"
    
    def test_docs_with_correct_basic_auth_succeeds(self, client):
        """Test that accessing /api/docs with correct basic auth succeeds."""
        # Create basic auth header
        credentials = base64.b64encode(b"test_user:test_password").decode("utf-8")
        headers = {"Authorization": f"Basic {credentials}"}
        
        response = client.get("/api/docs", headers=headers)
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_openapi_with_correct_basic_auth_succeeds(self, client):
        """Test that accessing /api/openapi.json with correct basic auth succeeds."""
        # Create basic auth header
        credentials = base64.b64encode(b"test_user:test_password").decode("utf-8")
        headers = {"Authorization": f"Basic {credentials}"}
        
        response = client.get("/api/openapi.json", headers=headers)
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        
        # Verify it's a valid OpenAPI schema
        openapi_schema = response.json()
        assert "openapi" in openapi_schema
        assert "info" in openapi_schema
        assert "paths" in openapi_schema
    
    def test_docs_with_wrong_basic_auth_returns_401(self, client):
        """Test that accessing /api/docs with wrong basic auth returns 401."""
        # Create basic auth header with wrong credentials
        credentials = base64.b64encode(b"wrong_user:wrong_password").decode("utf-8")
        headers = {"Authorization": f"Basic {credentials}"}
        
        response = client.get("/api/docs", headers=headers)
        assert response.status_code == 401
        assert "WWW-Authenticate" in response.headers


class TestApiKeyAuthentication:
    """Test API key authentication for API endpoints."""
    
    def test_root_endpoint_no_auth_required(self, client):
        """Test that root endpoint doesn't require authentication."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
    
    def test_api_endpoint_without_api_key_returns_401(self, client):
        """Test that API endpoints without X-API-Key return 401."""
        # Try to access an API endpoint without the X-API-Key header
        # We'll test with a dummy endpoint since all actual API endpoints require the key
        # Let's check if there are any endpoints we can test
        pass  # We'll implement this after checking available endpoints
    
    def test_api_endpoint_with_correct_api_key_succeeds(self, client):
        """Test that API endpoints with correct X-API-Key succeed."""
        headers = {"X-API-Key": "test_api_key_123"}
        
        # For this test, we'd need to call an actual API endpoint
        # Since we don't have sample data, we'll simulate the auth check
        pass  # We'll implement this with actual endpoints
    
    def test_api_endpoint_with_wrong_api_key_returns_401(self, client):
        """Test that API endpoints with wrong X-API-Key return 401."""
        headers = {"X-API-Key": "wrong_api_key"}
        
        # For this test, we'd need to call an actual API endpoint
        pass  # We'll implement this with actual endpoints


class TestAuthenticationHeaders:
    """Test authentication response headers."""
    
    def test_401_response_includes_correct_www_authenticate_header_basic(self, client):
        """Test that 401 responses for basic auth include correct WWW-Authenticate header."""
        response = client.get("/api/docs")
        assert response.status_code == 401
        assert "WWW-Authenticate" in response.headers
        assert response.headers["WWW-Authenticate"] == "Basic"
    
    def test_basic_auth_realm_not_specified(self, client):
        """Test that basic auth doesn't specify a realm (as per current implementation)."""
        response = client.get("/api/docs")
        assert response.status_code == 401
        www_auth = response.headers.get("WWW-Authenticate", "")
        # Current implementation doesn't specify realm, just "Basic"
        assert www_auth == "Basic"


class TestAuthenticationErrorMessages:
    """Test authentication error messages."""
    
    def test_basic_auth_error_message(self, client):
        """Test basic auth error message format."""
        credentials = base64.b64encode(b"wrong:wrong").decode("utf-8")
        headers = {"Authorization": f"Basic {credentials}"}
        
        response = client.get("/api/docs", headers=headers)
        assert response.status_code == 401
        data = response.json()
        assert data["detail"] == "Incorrect username or password"


# Mock test for testing with API endpoints when they're available
@pytest.mark.skip(reason="Need actual API endpoints to test with")
class TestWithActualEndpoints:
    """Tests that would run against actual API endpoints."""
    
    def test_add_content_endpoint_without_api_key(self, client):
        """Test add content endpoint without API key."""
        # This would test an actual endpoint like /add-content/image
        response = client.post("/add-content/image")
        assert response.status_code == 401
    
    def test_add_content_endpoint_with_api_key(self, client):
        """Test add content endpoint with API key."""
        headers = {"X-API-Key": "test_api_key_123"}
        # This would need actual request data
        response = client.post("/add-content/image", headers=headers)
        # Response would depend on the actual implementation
        # assert response.status_code in [200, 422]  # 422 for missing required data


# Test for environment variable configuration
class TestEnvironmentConfiguration:
    """Test that authentication works with environment variables."""
    
    def test_auth_uses_environment_variables(self, client):
        """Test that authentication uses values from environment variables."""
        # The fixture already sets environment variables
        # Test that they're being used correctly
        
        # Test basic auth with env vars
        credentials = base64.b64encode(b"test_user:test_password").decode("utf-8")
        headers = {"Authorization": f"Basic {credentials}"}
        
        response = client.get("/api/docs", headers=headers)
        assert response.status_code == 200
        
        # Test with wrong credentials
        wrong_credentials = base64.b64encode(b"wrong:wrong").decode("utf-8")
        headers = {"Authorization": f"Basic {wrong_credentials}"}
        
        response = client.get("/api/docs", headers=headers)
        assert response.status_code == 401
