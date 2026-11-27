from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel
app = FastAPI()

class Student(BaseModel):
    name : str
    department : str
    age : int


@app.get("/")
def home():
    return {
        "message":"welcome to student managemnet api"
    }

# Creating a Response Model
class StudentResponse(BaseModel):
    id : int
    name : str
    department : str
    age : int

# Creating the studebt database
students = [
    {
        "id":1,
        "name":"sama",
        "department":"AI",
        "age":19,
    },
    {
        "id":2,
        "name":"Dhan",
        "department":"python",
        "age":21
    },
    {
        "id":3,
        "name":"Rahul",
        "department":"cyber security",
        "age":21
    },
    {
        "id":4,
        "name":"Sara",
        "department":"computer scince",
        "age":24
    }
]

# Creating get students
@app.get("/students")
def get_students():
    return {
        "students":students
    }

# Retrival data using GET Method and retrvaling student by student id

@app.get("/students/{student_id}")
def get_student(student_id:int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(
        status_code = 404,
        detail = "Student not found"
    )

# Adding new student using POST Method

@app.post("/students",status_code = status.HTTP_201_CREATED)
def add_student(student:Student):
    new_student = {
        "id":len(students) + 1,
        "name":student.name,
        "department":student.department,
        "age":student.age
    }
    students.append(new_student)

    return {
        "message":"Student added sucessfully",
        "student":new_student
    }

# Updating existing student using PUT
@app.put("/students/{student_id}")
def update_student(student_id:int,updated_student:Student):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_student.name
            student["department"] = updated_student.department
            student["age"] = updated_student.age

            return {
                "message":"Student Updated sucessfully",
                "student":student
            }


# Creating new update pydentic model
class student_update(BaseModel):
    name:str | None = None
    department : str | None = None
    age : int | None = None


# Partail Update Using PATCH
@app.patch("/students/{student_id}")
def pathc_student(student_id : int , updated_data :student_update):
    for student in students:
        if student["id"] == student_id:
            update_fields = updated_data.model_dump(exclude_unset=True)
            student.update(update_fields)
            return {
                "message":"Student Partially Updetded successfully",
                "student":student
            }

    raise HTTPException(
        status_code = 404,
        detail = "student Not found"
    )

# DELETE method
@app.delete("/students/{student_id}")
def delete_student(student_id : int):
    for idx , student in enumerate(students):
        if student["id"] == student_id:
            deleted_student = students.pop(idx)

            return {
                "message":"Student Deleted sucessfully",
                "student":deleted_student
            }
    raise HTTPException(
        status_code = 404,
        details = "Student Not found"
    )
