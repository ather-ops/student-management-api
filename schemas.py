from pydantic import BaseModel

# Request model for students
class Stduent(BaseModel):
    name : str
    department : str
    age : int

# Response Model for students
class StudentResponse(BaseModel):
    id : int
    name : str
    department : str
    age : int

# Response model for partail update
class StudentUpdate(BaseModel):
    name : str |None = None
    department : str | None = None
    age : int | None = None

# Standard response for student operations
class StudentMessageResponse(BaseModel):
    message : str
    student : StudentResponse
