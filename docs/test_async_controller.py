#!/usr/bin/env python3
"""
Test async controller functions
"""

import sys
import os
import asyncio

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

async def test_register_controller():
    """Test the register controller function"""
    print("Testing register controller...")
    
    try:
        # Import all models first to ensure they're registered with SQLAlchemy
        from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
        
        from interfaces.http.auth import controllers
        from application.services.user.user_service import UserService
        from infrastructure.database.connection import get_db
        from infrastructure.repositories.sqlalchemy.user_repository import SQLAlchemyUserRepository
        
        # Get database session
        db = next(get_db())
        user_repo = SQLAlchemyUserRepository(db)
        user_service = UserService(user_repo)
        
        # Test the controller function
        result = await controllers.register("test@example.com", "password123", user_service)
        print(f"Register result: {result}")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"Error testing register controller: {e}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    """Main test function"""
    print("Testing async controller...")
    
    success = await test_register_controller()
    
    if success:
        print("Async controller working!")
    else:
        print("Async controller failed!")

if __name__ == "__main__":
    asyncio.run(main())
