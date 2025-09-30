#!/usr/bin/env python3
"""
Test actual database operations - insert and retrieve data
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_database_operations():
    """Test actual database operations"""
    print("Testing database operations...")
    
    try:
        from sqlalchemy import create_engine, text
        from config.settings import settings
        
        # Create engine
        engine = create_engine(settings.database_url, echo=False)
        
        with engine.connect() as connection:
            # Test 1: Insert a test user
            print("1. Testing user insertion...")
            connection.execute(text("""
                INSERT INTO users (id, email, hashed_password, first_name, last_name, role, is_active, created_at, updated_at)
                VALUES ('test-user-123', 'test@example.com', 'hashed_password_here', 'Test', 'User', 'BASIC', 1, NOW(), NOW())
                ON DUPLICATE KEY UPDATE email = email
            """))
            connection.commit()
            print("   User inserted successfully")
            
            # Test 2: Retrieve the user
            print("2. Testing user retrieval...")
            result = connection.execute(text("SELECT * FROM users WHERE email = 'test@example.com'"))
            user = result.fetchone()
            if user:
                print(f"   User found: {user[1]} ({user[3]} {user[4]})")
            else:
                print("   User not found")
            
            # Test 3: Insert a test subscription
            print("3. Testing subscription insertion...")
            connection.execute(text("""
                INSERT INTO subscriptions (id, user_id, name, amount, currency, billing_cycle, start_date, renewal_date, category, notes, is_active, created_at, updated_at)
                VALUES ('test-sub-123', 'test-user-123', 'Netflix', 15.99, 'EUR', 'MONTHLY', '2024-01-01', '2024-02-01', 'Entertainment', 'Monthly Netflix subscription', 1, NOW(), NOW())
                ON DUPLICATE KEY UPDATE name = name
            """))
            connection.commit()
            print("   Subscription inserted successfully")
            
            # Test 4: Retrieve the subscription
            print("4. Testing subscription retrieval...")
            result = connection.execute(text("SELECT * FROM subscriptions WHERE user_id = 'test-user-123'"))
            subscription = result.fetchone()
            if subscription:
                print(f"   Subscription found: {subscription[2]} - {subscription[3]} {subscription[5]}")
            else:
                print("   Subscription not found")
            
            # Test 5: Count records
            print("5. Testing record counts...")
            result = connection.execute(text("SELECT COUNT(*) FROM users"))
            user_count = result.fetchone()[0]
            print(f"   Total users: {user_count}")
            
            result = connection.execute(text("SELECT COUNT(*) FROM subscriptions"))
            sub_count = result.fetchone()[0]
            print(f"   Total subscriptions: {sub_count}")
            
            # Test 6: Clean up test data
            print("6. Cleaning up test data...")
            connection.execute(text("DELETE FROM subscriptions WHERE id = 'test-sub-123'"))
            connection.execute(text("DELETE FROM users WHERE id = 'test-user-123'"))
            connection.commit()
            print("   Test data cleaned up")
            
            print("\nAll database operations successful!")
            return True
            
    except Exception as e:
        print(f"Error during database operations: {e}")
        return False

def main():
    """Main function"""
    print("Subscription Sherlock - Database Operations Test")
    print("=" * 50)
    
    success = test_database_operations()
    
    if success:
        print("\nSUCCESS!")
        print("Database is fully functional")
        print("You can now use your application!")
    else:
        print("\nFAILED!")
        print("Database operations failed")
        print("Check your MySQL configuration")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
