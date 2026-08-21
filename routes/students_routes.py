from fastapi import APIRouter, Path, status, HTTPException, Body, Query, Request
from fastapi.responses import HTMLResponse
from typing import List
from bson import ObjectId
from pymongo import ReturnDocument
from fastapi.templating import Jinja2Templates

# Apne models aur database ko import karo
from models.student_schemas import StudentResponse, UpdateStudentModel, StudentRequest
from config.db import student_collection
from streaming.kafka_producer import publish_student_event

# Router instance banayein jisme pehle se hi prefix set ho sake
router = APIRouter(
    prefix="/students",  # Ab har endpoint ke aage automatic '/students' lag jayega
    tags=["Students Management APIs"] # Swagger docs mein clean indexing ke liye
)

templates = Jinja2Templates(directory='templates')

def serialize_student(student):
    return {
        "_id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "age": student["age"],
        "course": student["course"],
        "city": student["city"],
        "score": student["score"],
        "created_at": student.get("created_at"),
        "is_active": student.get("is_active", True)
    }

# Notice karo: Ab '@app.get' ki jagah '@router.get' use hoga
# Aur route mein '/students' likhne ki zaroori nahi kyunki upar prefix laga diya hai

@router.get("/", response_model=List[StudentResponse])
async def get_all_students():
    students_list = []
    async for student in student_collection.find():
        students_list.append(serialize_student(student))
    return students_list

@router.get("/portal", response_class=HTMLResponse)
async def view_students_portal(request: Request):
    student_list = []

    async for student in student_collection.find():
        student_list.append(serialize_student(student))
    return templates.TemplateResponse(
        request=request, 
        name="students.html",  # Ek baar check kar lena aapki file ka naam 'students.html' hai ya 'student.html'
        context={"students": student_list}
    )


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=dict)
async def create_student(student: StudentRequest):
    """
    Create a new student and publish event to Kafka
    """
    # Insert into MongoDB
    new_student = student.dict()
    result = await student_collection.insert_one(new_student)
    
    # Build event payload
    event_data = {
        "student_id": str(result.inserted_id),
        **new_student
    }
    
    # Publish to Kafka
    await publish_student_event("new_enrollment", event_data)
    
    return {
        "_id": str(result.inserted_id),
        "message": "Student created successfully! Event published to Kafka.",
        **new_student
    }


@router.put("/{student_id}", response_model=dict)
async def update_student(
    student_id: str = Path(..., description="The ObjectId of the student"),
    student_update: UpdateStudentModel = Body(...)
):
    """
    Update student details and publish update event to Kafka
    """
    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid student ID format"
        )
    
    # Update student in MongoDB
    update_data = {k: v for k, v in student_update.dict().items() if v is not None}
    
    updated_student = await student_collection.find_one_and_update(
        {"_id": ObjectId(student_id)},
        {"$set": update_data},
        return_document=ReturnDocument.AFTER
    )
    
    if not updated_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found"
        )
    
    # Publish to Kafka
    event_data = {
        "student_id": str(updated_student["_id"]),
        "updated_fields": update_data,
        "full_record": {k: str(v) if isinstance(v, ObjectId) else v for k, v in updated_student.items()}
    }
    await publish_student_event("student_updated", event_data)
    
    return {
        "_id": str(updated_student["_id"]),
        "message": "Student updated successfully! Event published to Kafka.",
        **serialize_student(updated_student)
    }
