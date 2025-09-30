#!/usr/bin/env python3
"""
Check if database tables were actually created
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def check_database_tables():
    """Check if all required tables exist in the database"""
    print("Checking database tables...")
    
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
            
            print(f"Found tables: {tables}")
            
            expected_tables = ['users', 'subscriptions', 'payments', 'notifications']
            
            print("\nChecking required tables:")
            all_exist = True
            for table in expected_tables:
                if table in tables:
                    print(f"Table '{table}' exists")
                    
                    # Check table structure
                    result = connection.execute(text(f"DESCRIBE {table}"))
                    columns = [row[0] for row in result.fetchall()]
                    print(f"   Columns: {columns}")
                else:
                    print(f"Table '{table}' MISSING")
                    all_exist = False
            
            if all_exist:
                print("\nAll required tables exist!")
                return True
            else:
                print("\nSome tables are missing")
                return False
                
    except Exception as e:
        print(f"Error checking tables: {e}")
        return False

def create_tables_if_missing():
    """Create tables if they don't exist"""
    print("\nCreating tables if missing...")
    
    try:
        # Import models to ensure they're registered
        from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
        print("Models imported successfully")
        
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

def main():
    """Main function"""
    print("Subscription Sherlock - Database Tables Check")
    print("=" * 50)
    
    # Check existing tables
    tables_exist = check_database_tables()
    
    if not tables_exist:
        print("\nTables missing, creating them...")
        create_success = create_tables_if_missing()
        
        if create_success:
            print("\nRe-checking tables...")
            check_database_tables()
        else:
            print("Failed to create tables")
    else:
        print("\nAll tables already exist!")
    
    return tables_exist

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
