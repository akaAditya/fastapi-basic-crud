import asyncio
import random
from datetime import datetime, timedelta, timezone

from faker import Faker

from config.db import student_collection

fake = Faker()
courses = ["FastAPI", "Python", "Data Engineering", "React.js", "Machine Learning", "SQL Masterclass"]
cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Pune", "Kolkata", "Chennai"]

async def insert_dummy_data(total_records=20000):
    print(f"⏳ Cloud par {total_records} dummy students ka data bhar rha hu...")
    dummy_student = []

    for _ in range(total_records):
        # Random date within last 365 days
        days_ago = random.randint(1, 365)
        created_at = datetime.now(tz=timezone.utc) - timedelta(days=days_ago)
        
        student = {
            "name": fake.first_name() + " " + fake.last_name(),
            "email": fake.email(),
            "age": random.randint(18, 45),
            "course": random.choice(courses),
            "city": random.choice(cities),
            "score": round(random.uniform(50, 100), 2),
            "created_at": created_at,
            "is_active": random.choice([True, True, True, False])
        }
        dummy_student.append(student)
    
    result = await student_collection.insert_many(dummy_student)
    print(f"✅ Success! {len(result.inserted_ids)} students database mein insert ho gaye!")
    print(f"📊 Sample record: {dummy_student[0]}")

asyncio.run(insert_dummy_data())