# Student Management API

A modular REST API built with **FastAPI** for managing students, teachers, and basic authentication. The project includes a Docker setup for running the API in a container.

![Student Management API](assets/student-management-api-cover.svg)

## Features

- Student CRUD operations
- Retrieve teachers and teacher details
- Basic OAuth2 password-flow demonstration
- Protected profile endpoint
- Request validation using Pydantic
- Modular architecture using routers and services
- Interactive API documentation with Swagger UI
- Dockerized application

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Docker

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
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Run Locally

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

Install dependencies and start the development server:

```bash
pip install -r requirements.txt
python -m fastapi dev main.py
```

The API will be available at `http://127.0.0.1:8000`.

## Run with Docker

Make sure Docker Desktop is running, then build the image from the project root:

```bash
docker build -t student-management-api .
```

Start the container:

```bash
docker run -d --name student-api -p 8000:8000 student-management-api
```

Open the API documentation at:

```text
http://localhost:8000/docs
```

Useful Docker commands:

```bash
docker ps
docker logs student-api
docker stop student-api
docker start student-api
docker rm -f student-api
```

To rebuild after changing the application:

```bash
docker rm -f student-api
docker build -t student-management-api .
docker run -d --name student-api -p 8000:8000 student-management-api
```

## Authentication Demo

Demo credentials:

- Username: `admin`
- Password: `admin123`

**Security note:** Authentication is educational only. It uses a demo token and plain-text credentials. Do not use it in production.

## Data Storage

Student and teacher records currently use in-memory data. Records reset when the application restarts. A database is a planned improvement.

## Future Improvements

- Database integration
- Password hashing and secure JWT authentication
- Role-based authorization
- Automated API testing
- Docker Compose

## Author

**Ather**  
GitHub: [@ather-ops](https://github.com/ather-ops)

Built as a hands-on FastAPI and Docker learning project.
