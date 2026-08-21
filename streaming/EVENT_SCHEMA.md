# Kafka Event Schemas

## Student Events Topic
**Topic Name:** `student-events`

### Event: new_enrollment
Published when a new student is registered.

```json
{
  "event_type": "new_enrollment",
  "timestamp": "2026-08-16T10:30:45.123456+00:00",
  "data": {
    "student_id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "age": 22,
    "course": "Data Engineering",
    "city": "Delhi",
    "score": 85.5,
    "created_at": "2026-08-16T10:30:45.123456+00:00",
    "is_active": true
  }
}
```

### Event: student_updated
Published when an existing student record is updated.

```json
{
  "event_type": "student_updated",
  "timestamp": "2026-08-16T10:35:20.654321+00:00",
  "data": {
    "student_id": "507f1f77bcf86cd799439011",
    "updated_fields": {
      "score": 92.0,
      "course": "Advanced Data Engineering"
    },
    "full_record": {
      "_id": "507f1f77bcf86cd799439011",
      "name": "John Doe",
      "email": "john@example.com",
      "age": 22,
      "course": "Advanced Data Engineering",
      "city": "Delhi",
      "score": 92.0,
      "created_at": "2026-08-16T10:30:45.123456+00:00",
      "is_active": true
    }
  }
}
```

## How to Consume Events

### Using Python Kafka Consumer
```python
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'student-events',
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    group_id='analytics-pipeline'
)

for message in consumer:
    print(f"Event Type: {message.value['event_type']}")
    print(f"Data: {message.value['data']}")
```

## Integration Points

### FastAPI Routes
- `POST /students/` - Creates student → publishes `new_enrollment`
- `PUT /students/{student_id}` - Updates student → publishes `student_updated`

### Consumer Applications
- Real-time analytics pipeline
- Data warehouse ingestion
- Event logging and monitoring
- Dashboard updates
