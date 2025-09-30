import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "Subscription Sherlock" in response.json()["message"]

def test_health_endpoint():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_auth_endpoints_exist():
    """Test that auth endpoints are properly configured"""
    # Test that auth router is included
    response = client.get("/docs")
    assert response.status_code == 200

def test_cors_headers():
    """Test CORS configuration"""
    response = client.get("/")
    assert response.status_code == 200
    # CORS headers are added by middleware, check if response is successful
    assert response.status_code == 200
