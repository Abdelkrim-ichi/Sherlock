#!/usr/bin/env python3
"""
Test the auth endpoint directly
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_auth_controller():
    """Test the auth controller directly"""
    print("Testing auth controller...")
    
    try:
        from interfaces.http.auth import controllers
        from application.services.user.auth_service import AuthService
        from application.services.user.user_service import UserService
        from unittest.mock import Mock
        
        # Create mock services
        mock_auth_service = Mock()
        mock_user_service = Mock()
        
        # Test the controller function
        print("Testing register controller...")
        result = controllers.register("test@example.com", "password123", mock_user_service)
        print(f"Register result: {result}")
        
        return True
        
    except Exception as e:
        print(f"Error testing auth controller: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_router_import():
    """Test router import"""
    print("Testing router import...")
    
    try:
        from interfaces.http.auth.router import router
        print(f"Router imported: {router}")
        print(f"Router routes: {[route.path for route in router.routes]}")
        return True
        
    except Exception as e:
        print(f"Error importing router: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("Testing auth endpoint...")
    
    # Test router import
    router_ok = test_router_import()
    
    # Test controller
    controller_ok = test_auth_controller()
    
    if router_ok and controller_ok:
        print("All tests passed!")
    else:
        print("Some tests failed!")

if __name__ == "__main__":
    main()
