# from fastapi import FastAPI, Request
# from fastapi.responses import HTMLResponse
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates
# from pydantic import BaseModel

# app = FastAPI()

# class Product(BaseModel):
#     name:str
#     price: float
#     description: str | None=None
#     stock:int

# @app.post('/products')
# def create_product(product: Product):
#     total_value = product.price * product.stock

#     return {
#         "status": "Product successfully added to DB",
#         "product_details": product,
#         "total_stock_value": total_value
#     }


# app.mount("/static", StaticFiles(directory="static"), name="static")
# templates = Jinja2Templates(directory="templates")

# @app.get("/{student_id}/")
# def get_student(student_id: int, query_params:str | None):
#     return {
#         "query": query_params,
#         "student-id":student_id
#     }

# # @app.get("/", response_class=HTMLResponse)
# # async def read_item(request: Request):
# #     return templates.TemplateResponse(request=request, name="index.html")


from fastapi import FastAPI, status, Path, Query, HTTPException, Body
from pydantic import BaseModel, Field
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from typing import List, Optional
from pymongo import ReturnDocument

app = FastAPI()

# ⚠️ APNI ATLAS STRING YAHAN PASTE KAREIN (Password zaroor badal lena)

# MONGO_DETAILS = "mongodb+srv://aditya_db_api:l3O8OLtol7QgXnEJ@apicluster.5zuugtt.mongodb.net/?appName=apiCluster"

# MongoDB client aur database initialize karein
client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.college_db  # Database ka naam
student_collection = database.get_collection("students")  # Table/Collection ka naam

# 1. INBOUND MODEL: User se data lene ke liye (Yahan ID ki zaroorat nahi hai)
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str

# 2. OUTBOUND MODEL: User ko data wapas bhejne ke liye (Yahan hum ID bhi bhejenge)
class StudentResponse(BaseModel):
    id : str
    name: str
    age: int
    course: str

# Data Validation ke liye Pydantic Model
class Student(BaseModel) :
    name: str
    age: int
    course: str

# 1. POST Endpoint: Data ko Atlas Cloud mein save karne ke liye
@app.post("/students/", status_code=status.HTTP_201_CREATED)
async def create_student(student: Student):
    student_dict = student.model_dump()  # Pydantic model ko dict mein badla
    result = await student_collection.insert_one(student_dict)  # Cloud mein insert kiya
    return {"message": "Data Atlas par save ho gaya!", "id": str(result.inserted_id)}

# 2. GET Endpoint: Saara data Cloud se mangwane ke liye
@app.get("/students/", response_model=List[StudentResponse])
async def get_students():
    students_list = []
    async for student in student_collection.find():
        students_list.append({
            "id": str(student["_id"]),
            "name": student["name"],
            "age": student["age"],
            "course": student["course"]
        })
    return students_list

@app.get('/students/id/{student_id}', response_model=StudentResponse)
async def fetch_details_of_student(
    student_id: str = Path(..., description="The Hexadecimal ObjectId of the student")
):
    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Valid ObjectId format bhejo bhai, yeh galat hai!"
        )
    student_details = await student_collection.find_one({"_id": ObjectId(student_id)})
    if student_details is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} database mein nahi mila."
        )

    return {
        "id": str(student_details["_id"]),
        "name": student_details["name"],
        "age": student_details["age"],
        "course": student_details["course"],
    }

@app.get('/students/{student_id}', status_code=status.HTTP_200_OK)
async def fetch_details_of_student_with_path(student_id :   int = Path(..., title="The ID of student", ge=1, le=1000)):
    # ge=1 matlab: Greater than or Equal to 1 (No negative numbers allowed)
    # le=1000 matlab: Less than or Equal to 1000
    return {"student_ID": student_id, "message": "Valid Student ID"}    

@app.get('/students/', status_code=status.HTTP_200_OK)
async def fetch_details_of_student_with_query(s_name:str = Query(None, min_length=3, max_length=20, pattern="^[a-zA-Z]+$")):
    return {"Name": s_name}


# Update modal:
class UpdateStudentModal(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=20)
    age: Optional[int] = Field(None, ge=18, le=50)
    course: Optional[str] = Field(None)

@app.put("/student/{student_id}", response_model=StudentResponse)
async def update_student(
    student_id: str = Path(..., description="The ID of the student to update"),
    # Body(..., embed=True) se documentation saaf rehti hai
    student_data: UpdateStudentModal = Body(...)
):
    # Hex ID check validation (Chapter 7 ka concept)
    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=400, detail="Invalid ObjectId format")
    
    # 2. Pydantic model se wahi data nikalein jo user ne bheja hai (exclude_unset=True)
    # Isse wo fields skip ho jayengi jo user ne request body mein nahi bheji hain
    update_dict = student_data.model_dump(exclude_unset=True)

    if len(update_dict) == 0:
        raise HTTPException(status_code=400, detail="Kam se kam ek field toh badlo bhai!")
    
    # 3. MongoDB mein update query chalayein
    # return_document=True se hume naya wala data return milta hai
    updated_student = await student_collection.find_one_and_update(
        {"_id": ObjectId(student_id)},
        {"$set": update_dict},
        return_document = ReturnDocument.AFTER
    )

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student nahi mila update karne ke liye")
    
    return {
        "id": str(updated_student["_id"]),
        "name": updated_student["name"],
        "age": updated_student["age"],
        "course": updated_student["course"]
    }


@app.delete('/students/{student_id}', status_code=status.HTTP_200_OK)
async def delete_student(
    student_id: str = Path(..., description='Remove student from DB')
):
    
    if not ObjectId.is_valid(student_id) :  return HTTPException(status_code=400, detail="Invalid ObjectId format")

    result = await student_collection.delete_one({"_id": ObjectId(student_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Student nahi mila delete karne ke liye!")
    
    return {"message": f"Student with ID {student_id} successfully deleted from Cloud!"}


@app.get("/students/advanced/", response_model=List[StudentResponse])
async def get_students_advanced(
    # 1. Pagination Parameters (Default: Page 1, Size 5)
    page: int = Query(1, ge=1, description="Page number shuru hota hai 1 se"),
    size: int = Query(5, ge=1, le=100, description="Ek page par kitne students dikhane hain"),
    
    # 2. Sorting Parameter
    sort_by: str = Query("name", description="Kis field par sort karna hai (name ya age)"),
    sort_order: int = Query(1, description="1 for Ascending, -1 for Descending"),
    
    # 3. Advanced Filter (Optional Age Range)
    min_age: Optional[int] = Query(None, ge=0),
    max_age: Optional[int] = Query(None, ge=0)
):
    # Step A: Filter Dictionary taiyar karo
    query_filter = {}
    
    # Agar user ne min_age ya max_age bheja hai toh MongoDB ki range query ($gte, $lte) lagao
    if min_age is not None or max_age is not None:
        query_filter["age"] = {}
        if min_age is not None:
            query_filter["age"]["$gte"] = min_age # Greater than or equal to
        if max_age is not None:
            query_filter["age"]["$lte"] = max_age # Less than or equal to

    # Step B: Pagination ke liye 'skip' calculate karo
    # Formula: (page - 1) * size
    # Agar page=2 aur size=5 hai, toh skip = (2-1)*5 = 5 records skip honge
    skip_records = (page - 1) * size

    students_list = []
    
    # Step C: MongoDB Query with Find, Sort, Skip, and Limit
    cursor = student_collection.find(query_filter).sort(sort_by, sort_order).skip(skip_records).limit(size)
    
    async for student in cursor:
        print(student, '==student')
        students_list.append({
            "id": str(student["_id"]),
            "name": student["name"],
            "age": student["age"],
            "course": student["course"]
        })
        
    return students_list