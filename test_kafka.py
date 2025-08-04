#!/usr/bin/env python3
"""
Simple Kafka connectivity test script
"""
import time
import json
from kafka import KafkaProducer, KafkaConsumer
from config import KAFKA_CONFIG

def test_kafka_producer():
    """Test Kafka producer connection"""
    print("Testing Kafka producer connection...")
    try:
        producer = KafkaProducer(
            bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            request_timeout_ms=30000,
            api_version_auto_timeout_ms=30000,
            retries=3,
            acks='all'
        )
        
        # Send a test message
        test_data = {'test': 'message', 'timestamp': time.time()}
        producer.send(KAFKA_CONFIG['topic'], value=test_data)
        producer.flush(timeout=10)
        print("✅ Kafka producer test successful!")
        producer.close()
        return True
    except Exception as e:
        print(f"❌ Kafka producer test failed: {e}")
        return False

def test_kafka_consumer():
    """Test Kafka consumer connection"""
    print("Testing Kafka consumer connection...")
    try:
        consumer = KafkaConsumer(
            KAFKA_CONFIG['topic'],
            bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
            value_deserializer=lambda x: json.loads(x.decode('utf-8')),
            auto_offset_reset='earliest',
            group_id='test_consumer_group',
            request_timeout_ms=60000,
            api_version_auto_timeout_ms=30000,
            session_timeout_ms=30000,
            heartbeat_interval_ms=3000
        )
        
        # Get topic metadata
        topics = consumer.topics()
        print(f"✅ Kafka consumer test successful! Available topics: {topics}")
        consumer.close()
        return True
    except Exception as e:
        print(f"❌ Kafka consumer test failed: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Testing Kafka connectivity...")
    print(f"Kafka config: {KAFKA_CONFIG}")
    
    producer_success = test_kafka_producer()
    consumer_success = test_kafka_consumer()
    
    if producer_success and consumer_success:
        print("🎉 All Kafka tests passed!")
    else:
        print("❌ Some Kafka tests failed!") 