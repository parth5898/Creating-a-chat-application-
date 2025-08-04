#!/usr/bin/env python3
"""
Test script to simulate frontend chatroom selection
"""

import requests
import json

def test_frontend_chatroom_selection():
    """Test frontend chatroom selection simulation"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Frontend Chatroom Selection")
    print("=" * 60)
    
    # Test 1: Check if the main page loads correctly
    print("\n1. Testing main page load...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Main page loads successfully")
            
            # Check if the chatroom elements are present in the HTML
            html_content = response.text
            
            # Check for chatroom elements
            if 'data-id="data-science-daily-dsm"' in html_content:
                print("✅ Data Science Daily DSM element found")
            else:
                print("❌ Data Science Daily DSM element NOT found")
                
            if 'data-id="data-science-kafka-team"' in html_content:
                print("✅ Data Science Kafka Team element found")
            else:
                print("❌ Data Science Kafka Team element NOT found")
                
            if 'data-id="general-discussion-group"' in html_content:
                print("✅ General Discussion Group element found")
            else:
                print("❌ General Discussion Group element NOT found")
                
            # Check for JavaScript functions
            if 'setupChatroomClickHandlers' in html_content:
                print("✅ setupChatroomClickHandlers function found")
            else:
                print("❌ setupChatroomClickHandlers function NOT found")
                
            if 'selectChat' in html_content:
                print("✅ selectChat function found")
            else:
                print("❌ selectChat function NOT found")
                
            if 'fetchChatroomHistory' in html_content:
                print("✅ fetchChatroomHistory function found")
            else:
                print("❌ fetchChatroomHistory function NOT found")
                
        else:
            print(f"❌ Main page failed to load: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing main page: {e}")
    
    # Test 2: Simulate chatroom API calls that the frontend would make
    print("\n2. Testing chatroom API calls (simulating frontend requests)...")
    chatrooms = [
        "Data Science Daily DSM",
        "Data Science Kafka Team", 
        "General Discussion Group"
    ]
    
    for chatroom in chatrooms:
        try:
            # Simulate the exact API call the frontend makes
            url = f"{base_url}/chatroom/{chatroom}"
            print(f"\n📋 Testing: {chatroom}")
            print(f"   URL: {url}")
            
            response = requests.get(url)
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                messages = response.json()
                print(f"   ✅ Retrieved {len(messages)} messages")
                
                if messages:
                    # Check message format (what frontend expects)
                    first_msg = messages[0]
                    required_fields = ['sender', 'message', 'timestamp']
                    missing_fields = [field for field in required_fields if field not in first_msg]
                    
                    if missing_fields:
                        print(f"   ❌ Missing fields in message: {missing_fields}")
                    else:
                        print(f"   ✅ Message format is correct")
                        print(f"   📝 Sample: {first_msg['sender']}: {first_msg['message'][:30]}...")
                else:
                    print("   ⚠️  No messages returned")
            else:
                print(f"   ❌ API call failed: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 Frontend simulation test completed!")
    print("\n📝 Next Steps:")
    print("1. Open browser to http://localhost:5000")
    print("2. Open Developer Tools (F12)")
    print("3. Go to Console tab")
    print("4. Click on a chatroom and check console output")
    print("5. Look for debug messages starting with 'Found 3 chatroom items'")

if __name__ == "__main__":
    test_frontend_chatroom_selection() 