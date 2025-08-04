#!/usr/bin/env python3
"""
Simple test to verify chatroom data is working
"""

import requests

def test_simple_chatroom():
    """Simple test to verify chatroom functionality"""
    print("🧪 Simple Chatroom Test")
    print("=" * 40)
    
    # Test one chatroom
    chatroom = "Data Science Daily DSM"
    url = f"http://localhost:5000/chatroom/{chatroom}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            messages = response.json()
            print(f"✅ SUCCESS: Retrieved {len(messages)} messages from '{chatroom}'")
            
            if messages:
                print("\n📝 First 3 messages:")
                for i, msg in enumerate(messages[:3]):
                    print(f"  {i+1}. {msg['sender']}: {msg['message']}")
                
                print(f"\n✅ The data is definitely there and accessible!")
                print(f"✅ You should see these messages when you click on '{chatroom}' in the web interface")
            else:
                print("⚠️  No messages found")
        else:
            print(f"❌ Failed to get messages: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 40)
    print("🏁 Test completed!")

if __name__ == "__main__":
    test_simple_chatroom() 