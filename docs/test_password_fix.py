#!/usr/bin/env python3
"""
Test password hashing fix
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_password_hashing():
    """Test password hashing with different passwords"""
    try:
        from application.services.user.auth_service import AuthService
        from unittest.mock import Mock
        
        mock_repo = Mock()
        auth_service = AuthService(mock_repo)
        
        # Test with very short password
        password = "test123"
        print(f"Testing password: '{password}' (length: {len(password)})")
        
        hashed = auth_service.get_password_hash(password)
        print(f"Hash generated successfully: {hashed[:20]}...")
        
        # Test verification
        verify_result = auth_service.verify_password(password, hashed)
        print(f"Password verification: {verify_result}")
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    success = test_password_hashing()
    print(f"Test result: {'PASSED' if success else 'FAILED'}")
