from fastapi import APIRouter, HTTPException, status

router = APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)

# Temporary in-memory teacher database
teachers = [
    {
        "id": 1,
        "name": "John",
        "subject": "Mathematics",
        "experience": 5
    },
    {
        "id": 2,
        "name": "Sarah",
        "subject": "Computer Science",
        "experience": 8
    },
    {
        "id": 3,
        "name": "David",
        "subject": "Physics",
        "experience": 4
    }
]


# GET: Retrieve all teachers
@router.get("/")
def get_teachers():
    return teachers


# GET: Retrieve teacher by ID
@router.get("/{teacher_id}")
def get_teacher(teacher_id: int):

    for teacher in teachers:
        if teacher["id"] == teacher_id:
            return teacher

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Teacher not found"
    )
