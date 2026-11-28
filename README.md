# Student Management API

A modular REST API built with **FastAPI** for managing students, teachers, and basic authentication.

## Features

- Student CRUD operations
- Retrieve teachers and teacher details
- Basic OAuth2 password-flow demonstration
- Protected profile endpoint
- Request validation using Pydantic
- Modular architecture using routers and services
- Interactive API documentation with Swagger UI

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- OAuth2 utilities

## Project Structure

```text
student-management-api/
├── main.py
├── schemas.py
├── routers/
│   ├── __init__.py
│   ├── students.py
│   ├── teachers.py
│   └── auth.py
├── services/
│   └── student_service.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/ather-ops/student-management-api.git
cd student-management-api
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m fastapi dev main.py
```

## API Documentation

Open the interactive Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Authentication Demo

Demo credentials:

- Username: `admin`
- Password: `admin123`

**Security note:** The authentication implementation is educational only. It uses a demo token and plain-text credentials. Do not use it in production.

## Data Storage

Student and teacher records currently use in-memory data. Records reset when the application restarts.

## Future Improvements

- Database integration
- Password hashing and JWT authentication
- Role-based authorization
- Automated API testing
- Docker deployment

## Author

Ather

Built as a hands-on FastAPI learning project.
