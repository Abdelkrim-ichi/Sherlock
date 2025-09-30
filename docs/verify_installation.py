#!/usr/bin/env python3
"""
Installation and Test Verification Script for Subscription Sherlock
This script will verify that all components are working correctly
"""

import sys
import os
import subprocess
import importlib

def check_python_version():
    """Check Python version"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print("❌ Python 3.9+ is required")
        return False
    else:
        print("✅ Python version is compatible")
        return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    required_packages = [
        "fastapi",
        "uvicorn[standard]",
        "sqlalchemy",
        "pydantic",
        "python-jose[cryptography]",
        "passlib[bcrypt]",
        "pytest",
        "pytest-asyncio",
        "httpx"
    ]
    
    for package in required_packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
            return False
    
    return True

def check_imports():
    """Check if all required modules can be imported"""
    print("\n🔍 Checking imports...")
    
    required_modules = [
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "pydantic",
        "jose",
        "passlib",
        "pytest"
    ]
    
    missing_modules = []
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - MISSING")
            missing_modules.append(module)
    
    return len(missing_modules) == 0

def run_basic_tests():
    """Run basic application tests"""
    print("\n🧪 Running basic tests...")
    
    try:
        # Test 1: Import main application
        print("Testing application import...")
        from main import app
        print("✅ Application imports successfully")
        
        # Test 2: Test FastAPI app creation
        print("Testing FastAPI app...")
        assert app is not None
        print("✅ FastAPI app created successfully")
        
        # Test 3: Test database models
        print("Testing database models...")
        from infrastructure.database.models.user_model import UserModel
        from infrastructure.database.models.subscription_model import SubscriptionModel
        print("✅ Database models import successfully")
        
        # Test 4: Test services
        print("Testing services...")
        from application.services.user.user_service import UserService
        from application.services.user.auth_service import AuthService
        print("✅ Services import successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic tests failed: {e}")
        return False

def run_pytest_tests():
    """Run pytest tests"""
    print("\n🧪 Running pytest tests...")
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", 
            "tests/", 
            "-v",
            "--tb=short"
        ], capture_output=True, text=True, timeout=60)
        
        print("Test Output:")
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("✅ All pytest tests passed!")
            return True
        else:
            print(f"❌ Some pytest tests failed (return code: {result.returncode})")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Tests timed out")
        return False
    except Exception as e:
        print(f"❌ Error running pytest: {e}")
        return False

def test_api_endpoints():
    """Test API endpoints using FastAPI test client"""
    print("\n🌐 Testing API endpoints...")
    
    try:
        from fastapi.testclient import TestClient
        from main import app
        
        client = TestClient(app)
        
        # Test root endpoint
        response = client.get("/")
        assert response.status_code == 200
        print("✅ Root endpoint works")
        
        # Test health endpoint
        response = client.get("/health")
        assert response.status_code == 200
        print("✅ Health endpoint works")
        
        # Test docs endpoint
        response = client.get("/docs")
        assert response.status_code == 200
        print("✅ API documentation works")
        
        return True
        
    except Exception as e:
        print(f"❌ API endpoint tests failed: {e}")
        return False

def main():
    """Main verification function"""
    print("🕵️‍♂️ Subscription Sherlock - Installation Verification")
    print("=" * 60)
    
    all_tests_passed = True
    
    # Check Python version
    if not check_python_version():
        all_tests_passed = False
    
    # Install dependencies
    if not install_dependencies():
        all_tests_passed = False
    
    # Check imports
    if not check_imports():
        all_tests_passed = False
    
    # Run basic tests
    if not run_basic_tests():
        all_tests_passed = False
    
    # Test API endpoints
    if not test_api_endpoints():
        all_tests_passed = False
    
    # Run pytest tests
    if not run_pytest_tests():
        all_tests_passed = False
    
    print("\n" + "=" * 60)
    if all_tests_passed:
        print("🎉 ALL TESTS PASSED! Your Subscription Sherlock application is working perfectly!")
        print("✅ Python environment: Ready")
        print("✅ Dependencies: Installed")
        print("✅ Application: Working")
        print("✅ API endpoints: Functional")
        print("✅ Tests: Passing")
        print("\n🚀 Your SaaS application is ready to use!")
    else:
        print("❌ Some tests failed. Please check the output above for details.")
        print("💡 Try running: pip install -r requirements.txt")
    
    return all_tests_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
