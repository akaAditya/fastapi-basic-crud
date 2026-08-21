"""
Kafka Producer Service for Student Events
Publishes events to Kafka when students are created or updated
"""
import json
import logging
from datetime import datetime, timezone
from kafka import KafkaProducer
from kafka.errors import KafkaError

logger = logging.getLogger(__name__)

# Kafka broker address (default: localhost:9092 for local development)
KAFKA_BOOTSTRAP_SERVERS = ["localhost:9092"]
KAFKA_TOPIC = "student-events"


class StudentEventProducer:
    """Producer for student lifecycle events"""
    
    def __init__(self, bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS):
        """Initialize Kafka Producer"""
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                acks='all',
                retries=3
            )
            logger.info(f"✅ Kafka Producer connected to {bootstrap_servers}")
        except Exception as e:
            logger.error(f"❌ Failed to connect to Kafka: {str(e)}")
            self.producer = None
    
    def publish_event(self, event_type: str, student_data: dict):
        """
        Publish student event to Kafka
        
        Args:
            event_type: Type of event (e.g., 'new_enrollment', 'student_updated')
            student_data: Student details dictionary
        
        Returns:
            bool: True if published successfully, False otherwise
        """
        if not self.producer:
            logger.warning("⚠️  Kafka producer not initialized. Event not published.")
            return False
        
        try:
            # Build event payload
            event_payload = {
                "event_type": event_type,
                "timestamp": datetime.now(tz=timezone.utc).isoformat(),
                "data": student_data
            }
            
            # Publish to Kafka
            future = self.producer.send(KAFKA_TOPIC, value=event_payload)
            record_metadata = future.get(timeout=10)
            
            logger.info(
                f"📤 Event published: {event_type} | Topic: {record_metadata.topic} | "
                f"Partition: {record_metadata.partition} | Offset: {record_metadata.offset}"
            )
            return True
            
        except KafkaError as e:
            logger.error(f"❌ Kafka error publishing event: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"❌ Unexpected error publishing event: {str(e)}")
            return False
    
    def close(self):
        """Close producer connection"""
        if self.producer:
            self.producer.close()
            logger.info("✅ Kafka Producer closed")


# Global producer instance
producer_instance = None


def get_producer() -> StudentEventProducer:
    """Get or create global producer instance"""
    global producer_instance
    if producer_instance is None:
        producer_instance = StudentEventProducer()
    return producer_instance


async def publish_student_event(event_type: str, student_data: dict) -> bool:
    """
    Async wrapper to publish student event
    
    Args:
        event_type: Type of event
        student_data: Student details
    
    Returns:
        bool: Success status
    """
    producer = get_producer()
    return producer.publish_event(event_type, student_data)
