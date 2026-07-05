from fastapi import APIRouter, Path, status, HTTPException, Body, Query, Request
from fastapi.responses import HTMLResponse
from typing import List
from bson import ObjectId
from pymongo import ReturnDocument
from fastapi.templating import Jinja2Templates

# Apne models aur database ko import karo
from models.student_schemas import StudentResponse, UpdateStudentModel, StudentRequest
from config.db import student_collection

# Router instance banayein jisme pehle se hi prefix set ho sake
router = APIRouter(
    prefix="/students",  # Ab har endpoint ke aage automatic '/students' lag jayega
    tags=["Students Management APIs"] # Swagger docs mein clean indexing ke liye
)

templates = Jinja2Templates(directory='templates')

# Notice karo: Ab '@app.get' ki jagah '@router.get' use hoga
# Aur route mein '/students' likhne ki zaroori nahi kyunki upar prefix laga diya hai

@router.get("/", response_model=List[StudentResponse])
async def get_all_students():
    students_list = []
    async for student in student_collection.find():
        students_list.append({
            "id": str(student["_id"]),
            "name": student["name"],
            "age": student["age"],
            "course": student["course"]
        })
    return students_list

@router.get("/portal", response_class=HTMLResponse)
async def view_students_portal(request: Request):
    student_list = []

    async for student in student_collection.find():
        student_list.append({
            "name": student["name"],
            "age": student["age"],
            "course": student["course"]
        })
    return templates.TemplateResponse(
        request=request, 
        name="students.html",  # Ek baar check kar lena aapki file ka naam 'students.html' hai ya 'student.html'
        context={"students": student_list}
    )
