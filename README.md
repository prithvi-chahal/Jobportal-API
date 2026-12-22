# Job Portal API

A RESTful Job Portal Backend built using Python and FastAPI.

This project allows candidates to search and apply for jobs, while employers can publish job openings and manage applications.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT Authentication
- Passlib (Password Hashing)
- Pytest

## Features

### Authentication
- User registration
- User login
- JWT-based authentication
- Password hashing

### Role-Based Access Control
- Candidate role
- Employer role
- Protected API endpoints

### Job Management
- Create jobs
- View all jobs
- Update jobs
- Delete jobs
- Search jobs by title and location
- Pagination

### Application Management
- Apply for jobs
- View candidate applications
- View employer applications
- Accept or reject applications

## Project Structure

```text
app/
    models/
    schemas/
    routers/
    utils/
    main.py
    database.py
    config.py

tests/
    test_main.py

requirements.txt
.gitignore
README.md
```

## Installation

1. Clone the repository.

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure `.env` file with PostgreSQL database URL and JWT secret key.

6. Run the application:

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, visit:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

```bash
pytest -v
```

## Author

Python Backend Developer | FastAPI | PostgreSQL