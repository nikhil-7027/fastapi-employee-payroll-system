# 👨‍💼 Employee Management System

A backend project built with **FastAPI, SQLAlchemy, PostgreSQL, Pydantic and Streamlit**.

The application provides REST APIs to manage departments and employees, with a Streamlit interface to use them from a browser. It implements a relational database design and request/response validation. I built it to learn backend development with Python and FastAPI.

## ✨ Key Features

- RESTful API built with FastAPI
- PostgreSQL database with SQLAlchemy ORM
- Request validation and response serialization using Pydantic
- Interactive API documentation with Swagger UI and ReDoc
- Department and employee management
- Department check before an employee is created or updated
- One-to-many relationship between departments and employees
- Streamlit interface with summary figures and charts
- Employee search, filters and CSV download

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| FastAPI | Backend REST API framework |
| SQLAlchemy 2.0 | ORM and database interaction |
| PostgreSQL | Relational database |
| Pydantic | Data validation and serialization |
| Streamlit | User interface |
| Requests | HTTP communication between Streamlit and FastAPI |
| Pandas | Tables and chart data |
| Uvicorn | ASGI server |

## 🏗️ System Architecture

```text
┌────────────────────────────┐
│    Streamlit Interface     │
└─────────────┬──────────────┘
              │ HTTP Requests
              ▼
┌────────────────────────────┐
│          FastAPI           │
│       REST API Layer       │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│         SQLAlchemy         │
│          ORM Layer         │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│         PostgreSQL         │
│        Relational DB       │
└────────────────────────────┘
```

## 📁 Project Structure

```text
fastapi-employee-payroll-system/
│
├── backened/
│   ├── database.py           # Database engine, session and Base
│   ├── main.py               # FastAPI application and routes
│   ├── models.py             # SQLAlchemy ORM models
│   ├── schemas.py            # Pydantic request/response schemas
│   └── test_connection.py    # Database connection check
│
├── Frontened/
│   ├── view1.py              # Basic Streamlit interface
│   └── view2.py              # Detailed Streamlit interface
│
├── .gitignore                # Git ignored files
└── README.md
```

## 🗄️ Database Design

The system uses two entities.

**Department**
- Department ID
- Department name
- Manager name

**Employee**
- Employee ID
- Name
- Email
- Salary
- Designation
- Joining date
- Department ID

The relationship can be represented as:

```text
Department
    │ 1
    │
    │ N
Employee
```

### Data Integrity

- Every employee must belong to an existing department.
- Required database columns cannot be empty (`NOT NULL`).
- `department_id` is a foreign key to the `Department` table.

## 📌 API Endpoints

The application provides 8 REST API endpoints.

### 🏢 Department Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/departments` | Retrieve all departments |
| GET | `/departments/{department_id}` | Retrieve a department by ID |
| POST | `/departments` | Create a new department |

### 👤 Employee Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/Employee/` | Retrieve all employees |
| GET | `/Employee/{employee_id}` | Retrieve an employee by ID |
| POST | `/Employee/` | Create a new employee |
| PUT | `/Employee/{employee_id}` | Update an employee |
| DELETE | `/Employee/{employee_id}` | Delete an employee |

## ⚙️ Core Business Logic

**Department Validation**
Before an employee is created or updated, the API checks that the department exists. If it does not, the request is rejected with `404`.

**Data Validation**
Pydantic schemas check name lengths, email format, date format and department ID range.

**Response Serialization**
Database records are converted into structured JSON responses using response schemas.

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10 or later
- PostgreSQL
- Git

### 2. Clone the Repository

```bash
git clone https://github.com/nikhil-7027/fastapi-employee-payroll-system.git
cd fastapi-employee-payroll-system
```

### 3. Create a Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install fastapi uvicorn "sqlalchemy>=2.0,<2.1" psycopg2-binary "pydantic[email]" "streamlit>=1.50" requests pandas
```

> SQLAlchemy 2.1 changes the default PostgreSQL driver, so keep the version below 2.1.

### 5. Create the PostgreSQL Database

```sql
CREATE DATABASE "DB_Employee";
```

### 6. Configure the Database URL

Update `backened/database.py` with your own credentials:

```python
DATABASE_URL = "postgresql://<username>:<password>@localhost:5432/DB_Employee"
```

Tables are created automatically when the application starts.

## ▶️ Running the Application

The application requires two processes.

### Step 1: Start FastAPI

```bash
cd backened
uvicorn main:app --reload
```

The API will be available at http://127.0.0.1:8000

### Step 2: Start Streamlit

Open a second terminal in the project root, activate the virtual environment and run:

```bash
streamlit run Frontened/view2.py
```

The interface will be available at http://localhost:8501

## 📚 API Documentation

FastAPI automatically provides interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Swagger UI can be used to test the endpoints directly from the browser.

## 🔄 Employee Creation Workflow

```text
Employee creation request
            │
            ▼
Validate request data ──── Invalid ───► 422 Error
            │
            ▼
Check department exists ── No ────────► 404 Error
            │ Yes
            ▼
Save employee in database
            │
            ▼
Return employee (201 Created)
```

## 🔐 Error Handling

- **404 Not Found:** the requested department or employee does not exist (get, create and update)
- **422 Unprocessable Entity:** invalid request data, handled by Pydantic validation

## ⚠️ Known Limitations

- The API does not enforce the salary range (1,000 to 3,000,000). Only the Streamlit forms do.
- A designation over 20 characters or an email over 30 characters causes a `500` error.
- Deleting an employee ID that does not exist returns `500` instead of `404`.
- There is no authentication.

## 🎯 Project Objectives

This project demonstrates practical implementation of:

- REST API development
- Backend application structure
- Relational database design
- ORM-based database operations
- Data validation
- CRUD operations
- Database relationships
- API documentation
- Connecting a Streamlit interface to an API
