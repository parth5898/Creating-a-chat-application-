#!/usr/bin/env python3
"""
Debug script to test chatroom data retrieval
"""

import requests
import json

def debug_chatroom_data():
    """Debug chatroom data retrieval"""
    base_url = "http://localhost:5000"
    
    print("🔍 Debugging Chatroom Data Retrieval")
    print("=" * 60)
    
    # Test all chatrooms
    chatrooms = [
        "Data Science Daily DSM",
        "Data Science Kafka Team", 
        "General Discussion Group"
    ]
    
    for chatroom in chatrooms:
        print(f"\n📋 Testing: {chatroom}")
        print("-" * 40)
        
        try:
            # Test the API endpoint
            url = f"{base_url}/chatroom/{chatroom}"
            print(f"URL: {url}")
            
            response = requests.get(url)
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                messages = response.json()
                print(f"✅ Retrieved {len(messages)} messages")
                
                if messages:
                    print("📝 Sample messages:")
                    for i, msg in enumerate(messages[:3]):  # Show first 3 messages
                        print(f"  {i+1}. {msg['sender']}: {msg['message'][:50]}...")
                    
                    # Show timestamp format
                    if 'timestamp' in messages[0]:
                        print(f"📅 Timestamp format: {messages[0]['timestamp']}")
                else:
                    print("⚠️  No messages found")
                    
            else:
                print(f"❌ Error: {response.text}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Debug completed!")
    
    # Test direct database query
    print("\n🗄️  Direct Database Check:")
    print("-" * 40)
    
    import mysql.connector
    from config import MYSQL_CONFIG
    
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor(dictionary=True)
        
        for chatroom in chatrooms:
            cursor.execute("""
                SELECT COUNT(*) as count 
                FROM chatroom_messages 
                WHERE chatroom_name = %s
            """, (chatroom,))
            result = cursor.fetchone()
            print(f"📊 {chatroom}: {result['count']} messages in database")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Database error: {e}")

if __name__ == "__main__":
    debug_chatroom_data() 