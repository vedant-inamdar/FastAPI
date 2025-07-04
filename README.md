# 📝 Todo API with FastAPI, SQLAlchemy & Alembic

This is a simple Todo API built using **FastAPI**, **SQLAlchemy**, and **Alembic**. It supports full CRUD operations and is compatible with PostgreSQL, MySQL, and SQLite.

---

## 🚀 Features

- Full RESTful API (GET, POST, PUT, PATCH, DELETE)
- Environment-based DB configuration
- SQLAlchemy ORM support
- Alembic for database migrations
- Modular architecture with controller/service/database layers
- PostgreSQL / MySQL / SQLite support
- Dependency injection for DB sessions

---

## ⚙️ Setup Instructions

### 🔧 1. Create and Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows - Command Prompt)
venv\Scripts\activate.bat

# To deactivate
deactivate
```

### 📦 2. Install Dependencies

#### Install all required packages

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

# Create a .env file in the project root with your DB credentials

### 🗃 4. Alembic Setup & Database Migrations

```bash
# Initialize Alembic
alembic init alembic

# Create a new migration file
alembic revision -m "initial migration"

# Apply the migration to the database
alembic upgrade head

# Rollback to base (optional)
alembic downgrade base
```

### ▶️ 5. Run the FastAPI Server

```bash
uvicorn main:app --reload
```
