# Temporary in-memory database

students = [
    {
        "id": 1,
        "name": "Sama",
        "department": "AI",
        "age": 19
    },
    {
        "id": 2,
        "name": "Dhan",
        "department": "Python",
        "age": 21
    },
    {
        "id": 3,
        "name": "Rahul",
        "department": "Cyber Security",
        "age": 21
    },
    {
        "id": 4,
        "name": "Sara",
        "department": "Computer Science",
        "age": 24
    }
]

# Getting all students
def get_all_students():
    return students

# Getting student by id
def get_student_by_id(student_id : int):
    for student in students:
        if student["id"] == student_id:
            return student

    return None

# Creating student
def create_student(student_data : dict):
    new_student= {
        "id":max((student["id"]for student in students),
                 default= 0) + 1,
                 **student_data
    }
    students.append(new_student)
    return new_student

# Updating student
def update_student(student_id: int, student_data : dict):
    student = get_student_by_id(student_id)

    if student is None:
        return None
    student.update(student_data)
    return student

# Delete a student
def delete_student(student_id :int):
    for index,student in enumerate(students):
        if student["id"] == student_id:
            return students.pop(index)
    return None
