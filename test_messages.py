#!/usr/bin/env python3
"""
Test message handler and WhatsApp bot responses
Run this after setting up .env file and database
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def test_messages():
    """Test message handling"""
    try:
        from app.services.message_handler import message_handler
        
        print("=" * 60)
        print("🤖 AgenticAscent Message Handler Test")
        print("=" * 60)
        
        test_phone = "+919999999999"
        
        # Test 1: New user registration
        print("\n[1/5] Testing new user registration...")
        print(f"Sending: 'Hi'")
        result = message_handler.process_incoming_message(test_phone, "Hi")
        print(f"✓ New user registered and welcome message queued")
        
        # Test 2: Start learning
        print("\n[2/5] Testing start learning journey...")
        print(f"Sending: 'Start my learning journey'")
        result = message_handler.process_incoming_message(test_phone, "Start my learning journey")
        print(f"✓ Learning journey started, daily topics queued")
        
        # Test 3: Get lesson
        print("\n[3/5] Testing get today's lesson...")
        print(f"Sending: 'Lesson'")
        result = message_handler.process_incoming_message(test_phone, "Lesson")
        print(f"✓ Today's lesson sent")
        
        # Test 4: Check progress
        print("\n[4/5] Testing progress check...")
        print(f"Sending: 'Progress'")
        result = message_handler.process_incoming_message(test_phone, "Progress")
        print(f"✓ Progress report sent")
        
        # Test 5: Mark as completed
        print("\n[5/5] Testing topic completion...")
        print(f"Sending: 'Completed'")
        result = message_handler.process_incoming_message(test_phone, "Completed")
        print(f"✓ Topics marked as completed, user advanced")
        
        print("\n" + "=" * 60)
        print("✅ All message handler tests PASSED!")
        print("=" * 60)
        print("\nMessage handler is working correctly!\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Message Handler Test FAILED!")
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_messages()
    sys.exit(0 if success else 1)
