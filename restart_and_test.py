#!/usr/bin/env python3
"""
Script to restart the chat application and test Kafka connectivity
"""
import subprocess
import time
import requests
import json

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def main():
    print("🔄 Restarting chat application...")
    
    # Stop existing containers
    print("Stopping existing containers...")
    success, stdout, stderr = run_command("cd chat_app && docker-compose down")
    if not success:
        print(f"Warning: Error stopping containers: {stderr}")
    
    # Start containers
    print("Starting containers...")
    success, stdout, stderr = run_command("cd chat_app && docker-compose up -d")
    if not success:
        print(f"Error starting containers: {stderr}")
        return
    
    print("Waiting for containers to start...")
    time.sleep(30)  # Wait for containers to fully start
    
    # Test Kafka connectivity
    print("Testing Kafka connectivity...")
    success, stdout, stderr = run_command("cd chat_app && docker-compose exec flask python test_kafka.py")
    if success:
        print("✅ Kafka connectivity test passed!")
    else:
        print(f"❌ Kafka connectivity test failed: {stderr}")
    
    # Test health endpoint
    print("Testing health endpoint...")
    try:
        response = requests.get("http://localhost:5000/health", timeout=10)
        if response.status_code == 200:
            health_data = response.json()
            print(f"✅ Health check passed: {health_data}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {e}")
    
    # Show logs
    print("\n📋 Recent logs:")
    success, stdout, stderr = run_command("cd chat_app && docker-compose logs --tail=20 flask")
    if success:
        print(stdout)
    else:
        print(f"Error getting logs: {stderr}")

if __name__ == "__main__":
    main() 