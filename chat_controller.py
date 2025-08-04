import time
import json
from kafka import KafkaProducer
from config import KAFKA_CONFIG

# Global Kafka producer variable
producer = None

def get_kafka_producer():
    global producer
    if producer is None:
        # Retry logic to connect to Kafka
        for attempt in range(10):
            try:
                producer = KafkaProducer(
                    bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
                    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                    # Add connection timeout settings
                    request_timeout_ms=30000,
                    api_version_auto_timeout_ms=30000,
                    # Add retry settings
                    retries=3,
                    acks='all'
                )
                print("✅ Kafka producer initialized successfully.")
                break
            except Exception as e:
                print(f"❌ Kafka connection failed (attempt {attempt + 1}): {e}. Retrying in 5 seconds...")
                time.sleep(5)
        else:
            raise Exception("❌ Could not connect to Kafka after several retries.")
    return producer

# Function to send message to Kafka topic
def send_message_kafka(sender, receiver, message):
    data = {
        'sender': sender,
        'receiver': receiver,
        'message': message
    }
    try:
        print(f"🔄 Attempting to send message: {data}")
        kafka_producer = get_kafka_producer()
        print(f"✅ Kafka producer obtained successfully")
        kafka_producer.send(KAFKA_CONFIG['topic'], value=data)
        print(f"📤 Message sent to Kafka topic: {KAFKA_CONFIG['topic']}")
        kafka_producer.flush(timeout=10)
        print(f"✅ Message sent from '{sender}' to '{receiver}'")
    except Exception as e:
        print(f"❌ Failed to send message to Kafka: {e}")
        import traceback
        traceback.print_exc()
