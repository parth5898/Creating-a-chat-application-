from kafka import KafkaConsumer # type: ignore
import json
import time
from config import KAFKA_CONFIG
from app.models.db_model import insert_message, insert_chatroom_message

print("Starting Kafka consumer...")
print(f"Connecting to Kafka at: {KAFKA_CONFIG['bootstrap_servers']}")
print(f"Listening to topic: {KAFKA_CONFIG['topic']}")

# Retry logic for Kafka connection
for attempt in range(10):
    try:
        print(f"Attempt {attempt + 1}: Trying to connect to Kafka...")
        consumer = KafkaConsumer(
            KAFKA_CONFIG['topic'],
            bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
            value_deserializer=lambda x: json.loads(x.decode('utf-8')),
            auto_offset_reset='earliest',
            group_id='chat_consumer_group',
            # Add connection timeout settings
            request_timeout_ms=60000,
            api_version_auto_timeout_ms=30000,
            # Add session timeout
            session_timeout_ms=30000,
            heartbeat_interval_ms=3000
        )
        print("✅ Kafka consumer connected successfully!")
        break
    except Exception as e:
        print(f"❌ Kafka connection failed (attempt {attempt + 1}): {e}")
        if attempt < 9:
            print("Retrying in 5 seconds...")
            time.sleep(5)
        else:
            print("❌ Could not connect to Kafka after several retries")
            raise Exception("Could not connect to Kafka after several retries")

print("Waiting for messages...")
try:
    # Add a timeout to prevent hanging
    for message in consumer:
        try:
            data = message.value
            print(f"Received message: {data}")
            
            # Check if this is a direct message or chatroom message
            if 'chatroom' in data:
                # This is a chatroom message - NO last seen tracking
                chatroom_name = data['chatroom']
                sender = data['sender']
                message_text = data['message']
                insert_chatroom_message(chatroom_name, sender, message_text)
                print(f"✅ Stored chatroom message in DB: {sender} in {chatroom_name}")
            elif 'sender' in data and 'receiver' in data:
                # This is a direct message - WITH last seen tracking
                sender = data['sender']
                receiver = data['receiver']
                message_text = data['message']
                insert_message(sender, receiver, message_text)
                print(f"✅ Stored direct message in DB: {sender} -> {receiver}")
            else:
                print(f"❌ Unknown message format: {data}")
                
        except Exception as e:
            print(f"Error processing message: {e}")
            import traceback
            traceback.print_exc()
except KeyboardInterrupt:
    print("Consumer stopped by user")
except Exception as e:
    print(f"Error in consumer: {e}")
    import traceback
    traceback.print_exc()
finally:
    consumer.close()
    print("Consumer closed")
