# Student Management API

A RESTful API built using **FastAPI** for managing student records. This project was developed as a hands-on backend learning project to understand API development, request validation, CRUD operations, and REST architecture.

## Features

- Retrieve all students
- Retrieve students by ID
- Create new students
- Update student records using PUT
- Partially update records using PATCH
- Delete students
- Pydantic request validation
- Response models
- HTTP status codes and error handling
- Interactive API documentation using Swagger UI

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

## API Documentation

Once the server is running:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/students` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve student by ID |
| POST | `/students` | Create student |
| PUT | `/students/{student_id}` | Update student |
| PATCH | `/students/{student_id}` | Partially update student |
| DELETE | `/students/{student_id}` | Delete student |

## Example Request

### Create Student

```json
{
  "name": "Zara",
  "department": "Artificial Intelligence",
  "age": 22
}
```

## Database

Currently uses a temporary in-memory Python list. Data resets when the application restarts. Persistent database integration is planned for a future improvement.

## Learning Objectives

- REST API development
- HTTP methods and status codes
- Pydantic data validation
- Request and response schemas
- CRUD operations
- Error handling
- Backend application structure

## Future Improvements

- SQLite/PostgreSQL database integration
- APIRouter modular architecture
- Authentication and authorization
- Automated API testing
- Docker containerization

---

Developed as part of my journey toward becoming an AI/ML Engineer and building production-ready AI applications.
