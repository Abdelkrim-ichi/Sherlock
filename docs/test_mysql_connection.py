#!/usr/bin/env python3
"""
MySQL Connection Test for Subscription Sherlock
This script tests the MySQL database connection
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_mysql_connection():
    """Test MySQL database connection"""
    print("Testing MySQL connection...")
    
    try:
        # Test PyMySQL import
        import pymysql
        print("PyMySQL imported successfully")
        
        # Test SQLAlchemy with MySQL
        from sqlalchemy import create_engine, text
        print("SQLAlchemy imported successfully")
        
        # Test connection string (root user, no password)
        database_url = "mysql+pymysql://root@localhost:3306/subscription_sherlock"
        print(f"Testing connection to: {database_url}")
        
        # Create engine
        engine = create_engine(database_url, echo=False)
        
        # Test connection
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1 as test"))
            row = result.fetchone()
            if row and row[0] == 1:
                print("MySQL connection successful!")
                return True
            else:
                print("MySQL connection failed - unexpected result")
                return False
                
    except ImportError as e:
        print(f"Import error: {e}")
        print("Install MySQL dependencies: pip install PyMySQL cryptography")
        return False
        
    except Exception as e:
        print(f"Connection error: {e}")
        print("Make sure MySQL is running and database exists")
        print("Check your credentials in the connection string")
        return False

def test_database_creation():
    """Test if we can create the database"""
    print("\nTesting database creation...")
    
    try:
        import pymysql
        
        # Connect to MySQL server (root user, no password)
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # No password
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            # Create database if it doesn't exist
            cursor.execute("CREATE DATABASE IF NOT EXISTS subscription_sherlock")
            cursor.execute("USE subscription_sherlock")
            print("Database 'subscription_sherlock' created/verified")
            
            # Test table creation
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS test_table (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100)
                )
            """)
            print("Test table created successfully")
            
            # Clean up
            cursor.execute("DROP TABLE IF EXISTS test_table")
            print("Test table cleaned up")
            
        connection.close()
        print("Database operations successful!")
        return True
        
    except Exception as e:
        print(f"Database creation error: {e}")
        print("Make sure MySQL is running and accessible")
        print("Check your MySQL credentials")
        return False

def main():
    """Main test function"""
    print("Subscription Sherlock - MySQL Connection Test")
    print("=" * 60)
    
    # Test 1: Basic connection
    connection_ok = test_mysql_connection()
    
    # Test 2: Database operations
    if connection_ok:
        database_ok = test_database_creation()
    else:
        database_ok = False
    
    print("\n" + "=" * 60)
    if connection_ok and database_ok:
        print("ALL TESTS PASSED!")
        print("MySQL connection working")
        print("Database operations working")
        print("Your application is ready to use MySQL!")
    else:
        print("Some tests failed")
        print("Check the error messages above")
        print("Make sure MySQL is installed and running")
        print("Verify your database credentials")
    
    return connection_ok and database_ok

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
