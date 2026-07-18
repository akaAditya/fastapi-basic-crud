import os
from datetime import timedelta, timezone, datetime
import jwt
from dotenv import load_dotenv
from passlib.context import CryptContext

load_dotenv()

pwd_context= CryptContext(schemes=["argon2"], deprecated="auto")

SECRET_KEY=os.getenv("SECRET_KEY", "SUPER_SECRET_STRONG_KEY_1234567890")
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

def get_password_hash(password: str) ->str: 
    return pwd_context.hash(password)

def verify_password(plain_password:str, hash_password:str) -> bool:
    return pwd_context.verify(plain_password, hash_password)

def create_access_token(data:dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt= jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    print(encoded_jwt, '==encoded jwt')
    print(SECRET_KEY, '==SECRET_KEY')
    print(ALGORITHM, '==ALGORITHM')
    return encoded_jwt