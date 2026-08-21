import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from routes.auth_routes import router as auth_router
from routes.students_routes import router as student_router


app = FastAPI(
    title="School Management System",
    description="Production-ready FastAPI CRUD with MongoDB Cloud",
    version="1.0.0"
)

origin = [
    "http://localhost:3000",
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origin,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Student router ko main app ke sath attach (include) karo
app.include_router(auth_router)
app.include_router(student_router)

@app.get("/")
def home():
    return {"message": "Welcome to School Management System API Server!"}

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    # --- PHASE 1: API Endpoint chalne se PEHLE ---
    start_time = time.perf_counter() # Precise timer shuru kiya
    
    # Request ko uske raste (endpoint) par aage bhej do
    response = await call_next(request)
    
    # --- PHASE 2: API Endpoint chalne ke BAAD ---
    process_time = time.perf_counter() - start_time
    
    # Response ke header mein process time jod do (frontend dev ke liye)
    response.headers["X-Process-Time"] = f"{process_time:.4f}s"
    
    # Data Engineering Style: Console mein log print karo
    print(f"📊 [LOG] Route: {request.url.path} | Method: {request.method} | Time Taken: {process_time:.4f} seconds")
    
    return response