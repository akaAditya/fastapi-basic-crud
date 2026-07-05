import asyncio
from faker import Faker
import random
from config.db import student_collection

fake = Faker()
courses = ["FastAPI", "Python", "Data Engineering", "React.js", "Machine Learning", "SQL Masterclass"]

async def insert_dummy_data(total_records=50):
    print(f"⏳ Cloud par {total_records} dummy students ka data bhar rha hu...")
    dummy_student = []

    for _ in range(total_records):
        student = {
            "name": fake.first_name(),
            "age": random.randint(18, 45),
            "course": random.choice(courses)
        }
        dummy_student.append(student)
    
    result = await student_collection.insert_many(dummy_student)
    print(f"✅ Success! {len(result.inserted_ids)} students database mein insert ho gaye!")

asyncio.run(insert_dummy_data())