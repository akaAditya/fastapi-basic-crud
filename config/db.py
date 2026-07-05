import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# 1. .env file ke andar jo variables hain, unhe process mein load karo
load_dotenv()

# 2. os.getenv se variables ki values ko read karo
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DATABASE_NAME")

# 3. MongoDB client ka async connection banayein
client = AsyncIOMotorClient(MONGO_URI)

# 4. Database aur Collection ko select karo
db = client[DB_NAME]
student_collection = db["students"]