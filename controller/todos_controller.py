from typing import Annotated
from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends, Path
from database import SessionLocal
from service.todos_service import TodoService
from sqlalchemy.orm import Session

router = APIRouter(prefix="/api/v1", tags=["todos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool

@router.get("/todos")
async def read_all(db: db_dependency):
    return TodoService.get_all_todos(db)

@router.get("/todos/{todo_id}")
async def read_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    return TodoService.get_todo_by_id(db, todo_id)

@router.post("/todos")
async def create_todo(db: db_dependency, todo_request: TodoRequest):
    return TodoService.create_todo(db, todo_request.model_dump())

@router.put("/todos/{todo_id}")
async def update_todo(
    db: db_dependency,
    todo_request: TodoRequest,
    todo_id: int = Path(gt=0)
):
    TodoService.update_todo(db, todo_id, todo_request.model_dump())

@router.delete("/todos/{todo_id}")
async def delete_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    TodoService.delete_todo(db, todo_id)

@router.options("/todos")
async def options_todos():
    return {
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
    }

@router.head("/todos")
async def head_todos():
    return

