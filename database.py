from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_DRIVER = os.getenv("DB_DRIVER")

# SQLALCHEMY_DATABASE_URL = 'sqlite:///./todos.db'

# pip install psycopg2-binary
# SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:pass123@localhost/todosserver'

# pip install pymysql
# SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:pass123@127.0.0.1:3306/todosserver'

SQLALCHEMY_DATABASE_URL = (
    f"{DB_DRIVER}://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Migration commands:
# pip install alembic
# alembic init alembic
# run this in vnev activate mode
# alembic revision -m "file_name"
# alembic upgrade head - (apply all available migrations)
# alembic downgrade base - (rollback to the very beginning)

# Note: use connect_args={'check_same_thread':False} only for sqllitedb
# engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread':False})

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()