from pydantic import BaseModel


# Request Model
class Student(BaseModel):
    name: str
    department: str
    age: int


# Response Model
class StudentResponse(BaseModel):
    id: int
    name: str
    department: str
    age: int


# Partial Update Model
class StudentUpdate(BaseModel):
    name: str | None = None
    department: str | None = None
    age: int | None = None


# Standard API Response Model
class StudentMessageResponse(BaseModel):
    message: str
    student: StudentResponse
