from fastapi import FastAPI
from routes.students_routes import router as student_router

app = FastAPI(
    title="School Management System",
    description="Production-ready FastAPI CRUD with MongoDB Cloud",
    version="1.0.0"
)

# Student router ko main app ke sath attach (include) karo
app.include_router(student_router)

@app.get("/")
def home():
    return {"message": "Welcome to School Management System API Server!"}