#!/usr/bin/env python3
"""
Database Migration Script for Subscription Sherlock
This script runs Alembic migrations to create database tables
"""

import sys
import os
import subprocess

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def run_migration():
    """Run database migrations"""
    print("Running database migrations...")
    
    try:
        # Import models to ensure they're registered
        from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
        print("Database models imported successfully")
        
        # Run alembic revision --autogenerate
        print("Generating migration...")
        result = subprocess.run([
            sys.executable, "-m", "alembic", "revision", "--autogenerate", "-m", "Initial migration"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("Migration generated successfully")
            print(result.stdout)
        else:
            print(f"Migration generation failed: {result.stderr}")
            return False
        
        # Run alembic upgrade head
        print("Applying migration...")
        result = subprocess.run([
            sys.executable, "-m", "alembic", "upgrade", "head"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("Migration applied successfully")
            print(result.stdout)
            return True
        else:
            print(f"Migration application failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"Migration error: {e}")
        return False

def test_database_tables():
    """Test if database tables were created"""
    print("\nTesting database tables...")
    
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
            
            expected_tables = ['users', 'subscriptions', 'payments', 'notifications', 'alembic_version']
            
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
    """Main migration function"""
    print("Subscription Sherlock - Database Migration")
    print("=" * 50)
    
    # Run migration
    migration_success = run_migration()
    
    if migration_success:
        # Test tables
        table_success = test_database_tables()
        
        if table_success:
            print("\n" + "=" * 50)
            print("MIGRATION SUCCESSFUL!")
            print("All database tables created")
            print("Your application is ready to use!")
        else:
            print("\n" + "=" * 50)
            print("MIGRATION PARTIALLY SUCCESSFUL")
            print("Migration ran but some tables may be missing")
    else:
        print("\n" + "=" * 50)
        print("MIGRATION FAILED")
        print("Check the error messages above")
    
    return migration_success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
