#!/usr/bin/env python3
"""
Test Supabase database connection and operations
Run this after setting up .env file
"""

import sys
import os
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def test_database():
    """Test all database operations"""
    try:
        from app.services.database import db
        
        print("=" * 60)
        print("🧪 AgenticAscent Database Connection Test")
        print("=" * 60)
        
        # Test 1: Connection
        print("\n[1/6] Testing connection...")
        active_users = db.get_active_users()
        print(f"✓ Connected to Supabase! Found {len(active_users)} active users")
        
        # Test 2: Create user
        print("\n[2/6] Creating test user...")
        phone = "+919876543210"
        test_user = db.create_user(phone, "Test Learner")
        print(f"✓ Created user:")
        print(f"  - Phone: {test_user['phone_number']}")
        print(f"  - Name: {test_user['name']}")
        print(f"  - Current Day: {test_user['current_day']}")
        user_id = test_user['id']
        
        # Test 3: Retrieve user
        print("\n[3/6] Retrieving user...")
        user = db.get_user(phone)
        print(f"✓ Retrieved user: {user['name']}")
        
        # Test 4: Update user
        print("\n[4/6] Updating user progress...")
        db.update_user(user_id, {"current_day": 3})
        updated = db.get_user_by_id(user_id)
        print(f"✓ Updated current_day to: {updated['current_day']}")
        
        # Test 5: Log daily progress
        print("\n[5/6] Logging daily progress...")
        progress = db.log_daily_progress(user_id, 3, 5, 6)
        print(f"✓ Logged daily progress for day 3")
        
        # Test 6: Log message
        print("\n[6/6] Logging message...")
        message = db.log_message(user_id, "test", "Hello World", "received")
        print(f"✓ Logged message")
        
        print("\n" + "=" * 60)
        print("✅ All database tests PASSED!")
        print("=" * 60)
        print("\nDatabase is working correctly and ready for testing!\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Database Test FAILED!")
        print(f"Error: {str(e)}")
        print("\nTroubleshooting steps:")
        print("1. Check if .env file exists and has correct values")
        print("2. Verify SUPABASE_URL and SUPABASE_KEY in .env")
        print("3. Check that Supabase tables are created")
        print("4. Verify internet connection to Supabase")
        return False

if __name__ == "__main__":
    success = test_database()
    sys.exit(0 if success else 1)
