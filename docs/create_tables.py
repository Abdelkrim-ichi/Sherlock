#!/usr/bin/env python3
"""
Create Database Tables Script
This script creates all database tables directly using SQLAlchemy
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    
    try:
        # Import models to ensure they're registered
        from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
        print("Database models imported successfully")
        
        # Import database connection
        from infrastructure.database.connection import Base, engine
        print("Database connection imported successfully")
        
        # Create all tables
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)
        print("Tables created successfully")
        
        return True
        
    except Exception as e:
        print(f"Error creating tables: {e}")
        return False

def test_tables():
    """Test if tables were created"""
    print("\nTesting created tables...")
    
    try:
        from sqlalchemy import create_engine, text
        from config.settings import settings
        
        # Create engine
        engine = create_engine(settings.database_url, echo=False)
        
        # Test connection and check tables
        with engine.connect() as connection:
            # Check if tables exist
            result = connection.execute(text("SHOW TABLES"))
            tables = [row[0] for row in result.fetchall()]
            
            expected_tables = ['users', 'subscriptions', 'payments', 'notifications']
            
            print(f"Found tables: {tables}")
            
            for table in expected_tables:
                if table in tables:
                    print(f"Table '{table}' exists")
                else:
                    print(f"Table '{table}' missing")
            
            if all(table in tables for table in expected_tables):
                print("All required tables created successfully!")
                return True
            else:
                print("Some tables are missing")
                return False
                
    except Exception as e:
        print(f"Table test error: {e}")
        return False

def main():
    """Main function"""
    print("Subscription Sherlock - Create Database Tables")
    print("=" * 50)
    
    # Create tables
    create_success = create_tables()
    
    if create_success:
        # Test tables
        test_success = test_tables()
        
        if test_success:
            print("\n" + "=" * 50)
            print("SUCCESS!")
            print("All database tables created")
            print("Your application is ready to use!")
        else:
            print("\n" + "=" * 50)
            print("PARTIAL SUCCESS")
            print("Tables created but some may be missing")
    else:
        print("\n" + "=" * 50)
        print("FAILED")
        print("Could not create tables")
        print("Check the error messages above")
    
    return create_success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
