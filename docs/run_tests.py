#!/usr/bin/env python3
"""
Test runner script for Subscription Sherlock
Run this script to execute all tests
"""

import sys
import subprocess
import os

def run_tests():
    """Run all tests for the Subscription Sherlock application"""
    print("Running Subscription Sherlock Tests...")
    print("=" * 50)
    
    # Check if pytest is available
    try:
        import pytest
        print("pytest is available")
    except ImportError:
        print("pytest not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pytest"])
        print("pytest installed")
    
    # Check if fastapi test client is available
    try:
        from fastapi.testclient import TestClient
        print("FastAPI test client is available")
    except ImportError:
        print("FastAPI test client not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "fastapi[all]"])
        print("FastAPI test client installed")
    
    # Run tests
    print("\nRunning tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", 
            "tests/", 
            "-v", 
            "--tb=short",
            "--color=yes"
        ], capture_output=True, text=True)
        
        print("Test Output:")
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("\nAll tests passed!")
            return True
        else:
            print(f"\nTests failed with return code: {result.returncode}")
            return False
            
    except Exception as e:
        print(f"Error running tests: {e}")
        return False

def check_dependencies():
    """Check if all required dependencies are available"""
    print("Checking dependencies...")
    
    required_modules = [
        'fastapi',
        'uvicorn',
        'sqlalchemy',
        'pydantic',
        'jose',
        'passlib',
        'pytest'
    ]
    
    missing = []
    for module in required_modules:
        try:
            __import__(module)
            print(f"{module}")
        except ImportError:
            print(f"{module} - MISSING")
            missing.append(module)
    
    if missing:
        print(f"\nMissing dependencies: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    
        print("All dependencies available")
    return True

def main():
    """Main test runner"""
    print("Subscription Sherlock - Test Suite")
    print("=" * 50)
    
    # Check dependencies first
    if not check_dependencies():
        print("\nDependency check failed. Please install missing dependencies.")
        return False
    
    # Run tests
    success = run_tests()
    
    if success:
        print("\nAll tests completed successfully!")
        print("Your Subscription Sherlock application is ready to go!")
    else:
        print("\nSome tests failed. Please check the output above.")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
