from fastapi import FastAPI
from routers.students import router as student_router
from routers.teachers import router as teacher_router
from routers.auth import router as auth_router

# FASTAPI application
app = FastAPI(
    title = "student managemant API",
    description="A modular REST API built with FastAPI",
    version = "1.0.0"
)

# Registarin the router

app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(auth_router)

# Home endpoint
@app.get("/")
def home():
    return {
        "message":"Welcoem to Student management API",
        "docs":"/docs"
    }
