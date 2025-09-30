#!/usr/bin/env python3
"""
Test FastAPI application
"""

import sys
import os
import asyncio
from fastapi.testclient import TestClient

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_fastapi_app():
    """Test FastAPI application"""
    print("Testing FastAPI application...")
    
    try:
        # Import all models first to ensure they're registered with SQLAlchemy
        from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
        
        from main import app
        from fastapi.testclient import TestClient
        
        # Create test client
        client = TestClient(app)
        
        # Test health endpoint
        print("Testing health endpoint...")
        response = client.get("/health")
        print(f"Health response: {response.status_code} - {response.json()}")
        
        # Test registration endpoint
        print("Testing registration endpoint...")
        response = client.post("/auth/register", json={"email": "newuser@example.com", "password": "test123"})
        print(f"Registration response: {response.status_code} - {response.json()}")
        
        return True
        
    except Exception as e:
        print(f"Error testing FastAPI app: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("Testing FastAPI application...")
    
    success = test_fastapi_app()
    
    if success:
        print("FastAPI application working!")
    else:
        print("FastAPI application failed!")

if __name__ == "__main__":
    main()
