#!/usr/bin/env python3
"""
Test script to verify frontend accessibility
"""

import requests
import time

def test_frontend_access():
    """Test if the frontend is accessible"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Frontend Accessibility")
    print("=" * 50)
    
    # Test 1: Main page
    print("\n1. Testing main page accessibility...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Main page is accessible")
            if "TeamTalk" in response.text:
                print("✅ TeamTalk interface detected")
            else:
                print("⚠️  TeamTalk interface not found in response")
        else:
            print(f"❌ Main page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error accessing main page: {e}")
    
    # Test 2: Admin dashboard
    print("\n2. Testing admin dashboard...")
    try:
        response = requests.get(f"{base_url}/admin")
        if response.status_code == 200:
            print("✅ Admin dashboard is accessible")
        else:
            print(f"❌ Admin dashboard failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error accessing admin dashboard: {e}")
    
    # Test 3: Health endpoint
    print("\n3. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            health_data = response.json()
            print("✅ Health endpoint is working")
            print(f"   Status: {health_data.get('status', 'unknown')}")
            print(f"   Kafka: {health_data.get('kafka_producer', 'unknown')}")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error accessing health endpoint: {e}")
    
    print("\n" + "=" * 50)
    print("🏁 Frontend accessibility test completed!")
    print("\n📝 Instructions for testing chatroom selection:")
    print("1. Open your browser and go to: http://localhost:5000")
    print("2. Enter a username when prompted (e.g., 'Jyothi', 'Bharath', etc.)")
    print("3. Click on any chatroom in the sidebar:")
    print("   - Data Science Daily DSM")
    print("   - Data Science Kafka Team") 
    print("   - General Discussion Group")
    print("4. You should see the chatroom messages load")
    print("5. Try sending a message - it should be stored in the database")

if __name__ == "__main__":
    test_frontend_access() 