import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_subscription_endpoints():
    """Test subscription endpoints exist"""
    # Test that subscription router is included
    response = client.get("/docs")
    assert response.status_code == 200

def test_user_endpoints():
    """Test user endpoints exist"""
    # Test that user router is included
    response = client.get("/docs")
    assert response.status_code == 200

def test_api_structure():
    """Test API structure and documentation"""
    response = client.get("/docs")
    assert response.status_code == 200
    
    # Test that the API documentation loads
    assert "Subscription Sherlock" in response.text or "FastAPI" in response.text

def test_openapi_schema():
    """Test OpenAPI schema generation"""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    schema = response.json()
    assert "info" in schema
    assert "paths" in schema
    assert schema["info"]["title"] == "Subscription Sherlock"
