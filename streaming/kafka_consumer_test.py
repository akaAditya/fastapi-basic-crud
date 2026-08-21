"""
Simple Kafka Consumer for Testing
Listens to student-events topic and prints messages
"""
import json
import logging
from kafka import KafkaConsumer
from kafka.errors import KafkaError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def consume_student_events():
    """
    Consume and print student events from Kafka
    """
    try:
        consumer = KafkaConsumer(
            'student-events',
            bootstrap_servers=['localhost:9092'],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            group_id='test-consumer-group',
            auto_offset_reset='earliest',
            enable_auto_commit=True
        )
        
        logger.info("✅ Kafka Consumer started. Listening to 'student-events' topic...")
        logger.info("Press Ctrl+C to stop")
        
        for message in consumer:
            event = message.value
            print("\n" + "="*60)
            print(f"📤 New Event Received")
            print(f"{'='*60}")
            print(f"Event Type: {event.get('event_type')}")
            print(f"Timestamp: {event.get('timestamp')}")
            print(f"Data: {json.dumps(event.get('data'), indent=2)}")
            print(f"{'='*60}\n")
    
    except KafkaError as e:
        logger.error(f"❌ Kafka error: {str(e)}")
        logger.error("Make sure Kafka is running on localhost:9092")
    except KeyboardInterrupt:
        logger.info("\n✅ Consumer stopped")
    except Exception as e:
        logger.error(f"❌ Unexpected error: {str(e)}")


if __name__ == "__main__":
    consume_student_events()
