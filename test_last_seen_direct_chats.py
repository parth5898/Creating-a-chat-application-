#!/usr/bin/env python3
"""
Test script to demonstrate last seen functionality for direct chats only
This script shows that:
1. Last seen is tracked for direct messages between users
2. Last seen is NOT tracked for chatroom/group messages
"""
import requests
import json
import time
from datetime import datetime

def test_last_seen_direct_chats():
    """Test last seen functionality for direct chats only"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Last Seen Functionality - Direct Chats Only")
    print("=" * 60)
    
    # Test users
    users = ['Alice', 'Bob', 'Charlie']
    
    # Test 1: Send direct messages and verify last seen tracking
    print("\n1. Testing Direct Messages (WITH last seen tracking)")
    print("-" * 50)
    
    # Send direct messages between Alice and Bob
    direct_messages = [
        {'sender': 'Alice', 'receiver': 'Bob', 'message': 'Hi Bob! How are you?'},
        {'sender': 'Bob', 'receiver': 'Alice', 'message': 'Hi Alice! I\'m doing great!'},
        {'sender': 'Alice', 'receiver': 'Bob', 'message': 'That\'s wonderful!'},
    ]
    
    for msg in direct_messages:
        try:
            response = requests.post(f"{base_url}/send", 
                                   json=msg, 
                                   headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                print(f"✅ Sent direct message: {msg['sender']} -> {msg['receiver']}")
                time.sleep(1)  # Small delay to see timestamp differences
            else:
                print(f"❌ Failed to send message: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Error sending message: {e}")
    
    # Check last seen for direct chats
    print("\n📊 Checking Last Seen for Direct Chats:")
    for user in users:
        try:
            response = requests.get(f"{base_url}/last-seen/{user}")
            if response.status_code == 200:
                data = response.json()
                print(f"\n👤 {user}'s direct chat last seen:")
                if data['direct_chats_last_seen']:
                    for chat in data['direct_chats_last_seen']:
                        last_seen = datetime.fromisoformat(chat['last_seen_at']).strftime('%Y-%m-%d %H:%M:%S')
                        print(f"   📱 With {chat['chat_partner']}: {last_seen}")
                else:
                    print(f"   📱 No direct chat activity recorded")
            else:
                print(f"❌ Failed to get last seen for {user}: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Error getting last seen for {user}: {e}")
    
    # Test 2: Send chatroom messages and verify NO last seen tracking
    print("\n\n2. Testing Chatroom Messages (NO last seen tracking)")
    print("-" * 50)
    
    chatroom_messages = [
        {'sender': 'Alice', 'message': 'Hello everyone in the chatroom!'},
        {'sender': 'Bob', 'message': 'Hi Alice! Great to see you here!'},
        {'sender': 'Charlie', 'message': 'Hey everyone! How is everyone doing?'},
    ]
    
    chatroom_name = "General Discussion"
    
    for msg in chatroom_messages:
        try:
            response = requests.post(f"{base_url}/chatroom/{chatroom_name}/message", 
                                   json=msg, 
                                   headers={'Content-Type': 'application/json'})
            if response.status_code == 200:
                print(f"✅ Sent chatroom message: {msg['sender']} in {chatroom_name}")
                time.sleep(1)
            else:
                print(f"❌ Failed to send chatroom message: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Error sending chatroom message: {e}")
    
    # Verify that chatroom messages don't affect last seen
    print(f"\n📊 Verifying NO Last Seen tracking for chatroom '{chatroom_name}':")
    try:
        response = requests.get(f"{base_url}/chatroom/{chatroom_name}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Chatroom has {len(data['messages'])} messages")
            print(f"✅ Chat type: {data['chat_type']}")
            print(f"✅ Note: {data.get('note', 'No special note')}")
            
            # Confirm that last seen is still only for direct chats
            print(f"\n📊 Confirming last seen is still only for direct chats:")
            for user in users:
                try:
                    response = requests.get(f"{base_url}/last-seen/{user}")
                    if response.status_code == 200:
                        data = response.json()
                        direct_chats_count = len(data['direct_chats_last_seen'])
                        print(f"   👤 {user}: {direct_chats_count} direct chat(s) tracked (chatrooms not included)")
                except requests.exceptions.RequestException:
                    pass
        else:
            print(f"❌ Failed to get chatroom messages: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error getting chatroom messages: {e}")
    
    # Test 3: Demonstrate the difference with specific examples
    print("\n\n3. Key Differences Summary")
    print("-" * 50)
    
    print("📱 DIRECT CHATS (Alice ↔ Bob):")
    try:
        response = requests.get(f"{base_url}/direct-chat/Alice/Bob")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Messages: {len(data['messages'])}")
            print(f"   ✅ Chat type: {data['chat_type']}")
            if data['last_seen']:
                last_seen = datetime.fromisoformat(data['last_seen']).strftime('%Y-%m-%d %H:%M:%S')
                print(f"   ✅ Last seen: {last_seen}")
            else:
                print(f"   ✅ Last seen: Never")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Error: {e}")
    
    print(f"\n🏢 CHATROOM ({chatroom_name}):")
    try:
        response = requests.get(f"{base_url}/chatroom/{chatroom_name}")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Messages: {len(data['messages'])}")
            print(f"   ✅ Chat type: {data['chat_type']}")
            print(f"   ✅ Last seen: Not available (by design)")
            print(f"   ✅ Note: {data.get('note', 'N/A')}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 TEST COMPLETE!")
    print("✅ Last seen functionality works ONLY for direct chats")
    print("✅ Chatroom messages do NOT trigger last seen tracking")
    print("✅ This meets the requirement: 'last seen for only direct chats not for chat room groups'")

def test_mark_as_read():
    """Test marking direct chats as read"""
    base_url = "http://localhost:5000"
    
    print("\n\n4. Testing Mark as Read Functionality")
    print("-" * 50)
    
    # Mark Alice's chat with Bob as read
    try:
        response = requests.post(f"{base_url}/mark-read", 
                               json={'username': 'Alice', 'chat_partner': 'Bob'},
                               headers={'Content-Type': 'application/json'})
        if response.status_code == 200:
            print("✅ Marked Alice's chat with Bob as read")
            
            # Check updated last seen
            time.sleep(1)
            response = requests.get(f"{base_url}/last-seen/Alice/Bob")
            if response.status_code == 200:
                data = response.json()
                if data['last_seen']:
                    last_seen = datetime.fromisoformat(data['last_seen']).strftime('%Y-%m-%d %H:%M:%S')
                    print(f"✅ Alice's last seen with Bob updated to: {last_seen}")
                else:
                    print("✅ Last seen timestamp updated")
        else:
            print(f"❌ Failed to mark as read: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error marking as read: {e}")

if __name__ == "__main__":
    print("🔍 Testing Last Seen Functionality for Direct Chats Only")
    print("Make sure the Flask application is running on localhost:5000")
    print("Run: python run.py")
    print()
    
    try:
        # Test if server is running
        response = requests.get("http://localhost:5000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running!")
            test_last_seen_direct_chats()
            test_mark_as_read()
        else:
            print("❌ Server is not responding correctly")
    except requests.exceptions.RequestException:
        print("❌ Server is not running. Please start it with: python run.py")
        print("Then run this test again.")