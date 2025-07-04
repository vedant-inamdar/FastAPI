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
python -m venv venv
```

```bash
venv\Scripts\activate.bat
```

```bash
deactivate
```

### 📦 2. Install Dependencies

#### Install all required packages

```bash
pip install -r requirements.txt
```

### 🛠 3. Set Up Environment Variables

#### Create a .env file in the project root with your DB credentials

```bash
DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_DRIVER=
```

### 🗃 4. Alembic Setup & Database Migrations

```bash
alembic init alembic
```

```bash
alembic revision -m "initial migration"
```

```bash
alembic upgrade head
```

```bash
alembic downgrade base
```

### ▶️ 5. Run the FastAPI Server

```bash
uvicorn main:app --reload
```
