from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

class StudentRequest(BaseModel):
    name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=18)
    course: str = Field(..., min_length=3)
    city: str = Field(..., min_length=2)
    score: float = Field(..., ge=0.0, le=100.0, description='Score must be between 0 and 100')
    created_at: Optional[datetime] = Field(default=None, description='Timestamp of when the student was created')
    is_active: bool = Field(default=True, description='Indicates if the student is currently active')

class StudentResponse(BaseModel):
    id: str = Field(alias='_id')
    name: str
    email: EmailStr
    age: int
    course: str
    city: str
    score: float
    created_at: Optional[datetime] = None
    is_active: bool

class UpdateStudentModel(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=20)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=18, le=50)
    course: Optional[str] = Field(None, min_length=3)
    city: Optional[str] = Field(None, min_length=2)
    score: Optional[float] = Field(None, ge=0.0, le=100.0)
    is_active: Optional[bool] = None