from fastapi import FastAPI
from routes.emp_route import router as emp_router

app = FastAPI(
    title="employee leave Management API",
    description="employee leave CRUD Application using FastAPI",
    version="1.0.0"
)

# Register student routes
app.include_router(emp_router)