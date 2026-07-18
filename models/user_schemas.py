from pydantic import BaseModel, EmailStr, Field


class UserRegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=72, description='Atleast 6 characters')

class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str