#!/usr/bin/env python3
"""
Test script to send a new message to a chatroom and verify storage
"""

import requests
import time
import mysql.connector
from config import MYSQL_CONFIG

def test_send_message():
    """Test sending a new message to a chatroom"""
    print("🧪 Testing Message Sending and Storage")
    print("=" * 50)
    
    # Get current message count
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM chatroom_messages")
    initial_count = cursor.fetchone()[0]
    print(f"📊 Initial message count: {initial_count}")
    conn.close()
    
    # Send a test message
    test_message = {
        "sender": "TestUser",
        "message": f"Test message at {time.strftime('%H:%M:%S')} - This should be stored in database"
    }
    
    print(f"\n📤 Sending test message...")
    print(f"   Sender: {test_message['sender']}")
    print(f"   Message: {test_message['message']}")
    
    try:
        response = requests.post(
            "http://localhost:5000/chatroom/Data Science Daily DSM/message",
            json=test_message,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print("✅ Message sent successfully via API")
        else:
            print(f"❌ Failed to send message: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Error sending message: {e}")
        return
    
    # Wait a moment for the message to be processed
    time.sleep(2)
    
    # Check if message was stored in database
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    # Get new message count
    cursor.execute("SELECT COUNT(*) as count FROM chatroom_messages")
    new_count = cursor.fetchone()['count']
    print(f"📊 New message count: {new_count}")
    
    if new_count > initial_count:
        print("✅ Message count increased - message was stored!")
    else:
        print("❌ Message count did not increase")
    
    # Get the most recent message
    cursor.execute("""
        SELECT * FROM chatroom_messages 
        ORDER BY created_at DESC 
        LIMIT 1
    """)
    latest_message = cursor.fetchone()
    
    if latest_message:
        print(f"\n📝 Latest message in database:")
        print(f"   ID: {latest_message['id']}")
        print(f"   Sender: {latest_message['sender']}")
        print(f"   Message: {latest_message['message']}")
        print(f"   Chatroom: {latest_message['chatroom_name']}")
        print(f"   Created: {latest_message['created_at']}")
        
        if latest_message['sender'] == test_message['sender'] and test_message['message'] in latest_message['message']:
            print("✅ Latest message matches our test message!")
        else:
            print("❌ Latest message does not match our test message")
    
    conn.close()
    
    print("\n" + "=" * 50)
    print("🏁 Test completed!")

if __name__ == "__main__":
    test_send_message() 