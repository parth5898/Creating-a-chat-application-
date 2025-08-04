#!/usr/bin/env python3
"""
Test script to verify chatroom functionality
"""

import requests
import json
import time

def test_chatroom_functionality():
    """Test chatroom message storage and retrieval"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Chatroom Functionality")
    print("=" * 50)
    
    # Test 1: Get chatroom messages
    print("\n1. Testing chatroom message retrieval...")
    try:
        response = requests.get(f"{base_url}/chatroom/Data Science Daily DSM")
        if response.status_code == 200:
            messages = response.json()
            print(f"✅ Successfully retrieved {len(messages)} messages from 'Data Science Daily DSM'")
            for msg in messages:
                print(f"   - {msg['sender']}: {msg['message']}")
        else:
            print(f"❌ Failed to retrieve messages: {response.status_code}")
    except Exception as e:
        print(f"❌ Error retrieving messages: {e}")
    
    # Test 2: Add a new chatroom message
    print("\n2. Testing chatroom message addition...")
    try:
        test_message = {
            "sender": "TestUser",
            "message": f"Test message at {time.strftime('%H:%M:%S')}"
        }
        response = requests.post(
            f"{base_url}/chatroom/Data Science Daily DSM/message",
            json=test_message,
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            print("✅ Successfully added message to chatroom")
        else:
            print(f"❌ Failed to add message: {response.status_code}")
    except Exception as e:
        print(f"❌ Error adding message: {e}")
    
    # Test 3: Verify the message was stored
    print("\n3. Verifying message was stored...")
    try:
        response = requests.get(f"{base_url}/chatroom/Data Science Daily DSM")
        if response.status_code == 200:
            messages = response.json()
            latest_message = messages[-1] if messages else None
            if latest_message and latest_message['sender'] == 'TestUser':
                print("✅ Message was successfully stored in database")
            else:
                print("❌ Message was not found in database")
        else:
            print(f"❌ Failed to retrieve messages: {response.status_code}")
    except Exception as e:
        print(f"❌ Error verifying message: {e}")
    
    # Test 4: Test other chatrooms
    print("\n4. Testing other chatrooms...")
    chatrooms = ["Data Science Kafka Team", "General Discussion Group"]
    for chatroom in chatrooms:
        try:
            response = requests.get(f"{base_url}/chatroom/{chatroom}")
            if response.status_code == 200:
                messages = response.json()
                print(f"✅ {chatroom}: {len(messages)} messages")
            else:
                print(f"❌ {chatroom}: Failed to retrieve messages")
        except Exception as e:
            print(f"❌ {chatroom}: Error - {e}")
    
    print("\n" + "=" * 50)
    print("🏁 Chatroom functionality test completed!")

if __name__ == "__main__":
    test_chatroom_functionality() 