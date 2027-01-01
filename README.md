# Student Management API

A RESTful Student Management backend built with **FastAPI**, **SQLAlchemy**, **Pydantic**, and **SQLite**.

## Features
- Create, read, update, and delete (CRUD) student records
- Request and response validation with Pydantic schemas
- Duplicate roll number and email validation
- Interactive Swagger UI documentation at `/docs`

## Setup & Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload