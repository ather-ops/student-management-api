from schemas import (Student,StudentResponse,StudentMessageResponse,StudentUpdate)
from fastapi import APIRouter , HTTPException, status
from services import student_service

router = APIRouter(
    prefix = "/students",
    tags = ["students"]
)

# GET : Retrive all students
@router.get("/",response_model=list[StudentResponse])
def get_students():
    return student_service.get_all_students()

# GET : Retrive student by od
@router.get("/{student_id}",response_model =StudentResponse)
def get_student(student_id :int):
    student = student_service.get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Student not found"
        )
    return student

# POST : Creating a new student
@router.post("/",status_code = status.HTTP_201_CREATED,
             response_model = StudentMessageResponse)
def add_student(student:Student):
    new_student = student_service.create_student(student.model_dump())
    return {
        "message":"Student created successfully",
        "student":new_student
    }

# PUT : Completely upate a student
@router.put("/{student_id}",response_model = StudentMessageResponse)
def update_student(student_id:int,updated_student:Student):
    student = student_service.update_student(
        student_id,
        updated_student.model_dump()
    )

    if student is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Student Not found"
        )
    return {
        "message":"Student updated successfully",
        "student":student
    }

# PATCH : partaiily update
@router.patch("/{student_id}",response_model = StudentMessageResponse)
def patch_student(student_id : int, updated_data : StudentUpdate):
    student = student_service.update_student(
        student_id,
        updated_data.model_dump(exclude_unset = True)
    )

    if student is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Student not found"
        )
    return {
        "message":"Student partailly updated succesfully",
        "student":student
    }

# DELETE : Deleting the student
@router.delete("/{student_id}",response_model = StudentMessageResponse)
def delete_student(student_id: int):

    deleted_student = student_service.delete_student(student_id)

    if deleted_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully",
        "student": deleted_student
    }
