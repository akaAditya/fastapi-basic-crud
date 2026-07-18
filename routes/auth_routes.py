from fastapi import APIRouter, HTTPException, status
from config.db import db
from models.user_schemas import UserRegisterRequest, UserLoginRequest
from config.security import get_password_hash, create_access_token, verify_password

router = APIRouter(prefix="/auth", tags=["Authentication & Security"])

user_collection = db["users"]

@router.post('/register', status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserRegisterRequest):

    existing_user= await user_collection.find_one({"email": user_data.email})

    if existing_user:
        return HTTPException(status_code=400, detail="email already exist")
    
    hashed_password= get_password_hash(user_data.password)
    print(user_data)

    new_user={
        "username":user_data.username,
        "email":user_data.email,
        "password":hashed_password
    }
    await user_collection.insert_one(new_user)
    return {"message": "User successfully registered! Ab aap login kar sakte ho."}

@router.post('/login', status_code=status.HTTP_202_ACCEPTED)
async def login_user(login_data: UserLoginRequest):
    user= await user_collection.find_one({"email": login_data.email})

    if not user:
        return HTTPException(status_code=400, detail="wrong email or password")
    
    is_password_correct=verify_password(login_data.password, user["password"])

    print("checking password:::::::", login_data.password, user["password"])

    if not is_password_correct:
        return HTTPException(status_code=400, detail="wrong email or password")
    
    token_payload={
        "sub": str(user["_id"]),
        "email": user["email"],
        "username": user["username"]
    }

    access_token = create_access_token(token_payload)

    return {
        "access-token": access_token,
        "token-type": "bearer"
    }

