from pydantic import BaseModel, Field
from typing import Optional

class StudentRequest(BaseModel):
    name: str = Field(..., min_length=3)
    age: int = Field(..., ge=18)
    course: str

class StudentResponse(BaseModel):
    id: str
    name: str
    age: int
    course: str

class UpdateStudentModel(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=20)
    age: Optional[int] = Field(None, ge=18, le=50)
    course: Optional[str] = Field(None)