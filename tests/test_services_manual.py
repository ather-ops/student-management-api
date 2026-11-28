from services.student_service import (get_all_students,get_student_by_id,create_student,update_student,delete_student)

# Getting all studnets
print("All studnets :\n",get_all_students())
#Getting studebt by ID
print("Get student by id : \n",get_student_by_id(1))

# Creating A new student
print("New Student : \n",create_student({
    "name":"alice",
    "department":"leetcode",
    "age":21
}))

# Deleting studnet by its id
print("Deleted student :\n",delete_student(2))
