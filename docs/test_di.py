#!/usr/bin/env python3
"""
Test dependency injection
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_dependency_injection():
    """Test dependency injection"""
    print("Testing dependency injection...")
    
    try:
        from api.dependencies.di import get_auth_service, get_user_service
        from infrastructure.database.connection import get_db
        from sqlalchemy.orm import Session
        
        # Test database session
        print("Testing database session...")
        db_gen = get_db()
        db = next(db_gen)
        print(f"Database session: {db}")
        
        # Test user repository
        print("Testing user repository...")
        from infrastructure.repositories.sqlalchemy.user_repository import SQLAlchemyUserRepository
        user_repo = SQLAlchemyUserRepository(db)
        print(f"User repository: {user_repo}")
        
        # Test auth service
        print("Testing auth service...")
        from application.services.user.auth_service import AuthService
        auth_service = AuthService(user_repo)
        print(f"Auth service: {auth_service}")
        
        # Test user service
        print("Testing user service...")
        from application.services.user.user_service import UserService
        user_service = UserService(user_repo)
        print(f"User service: {user_service}")
        
        return True
        
    except Exception as e:
        print(f"Error testing dependency injection: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("Testing dependency injection...")
    
    success = test_dependency_injection()
    
    if success:
        print("Dependency injection working!")
    else:
        print("Dependency injection failed!")

if __name__ == "__main__":
    main()
