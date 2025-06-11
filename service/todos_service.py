from sqlalchemy.orm import Session
from models import Todos
from fastapi import HTTPException
from starlette import status

class TodoService:
    @staticmethod
    def get_all_todos(db: Session):
        return db.query(Todos).all()

    @staticmethod
    def get_todo_by_id(db: Session, todo_id: int):
        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Todo not found.'
            )
        return todo

    @staticmethod
    def create_todo(db: Session, todo_data: dict):
        todo = Todos(**todo_data)
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

    @staticmethod
    def update_todo(db: Session, todo_id: int, todo_data: dict):
        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Todo not found.'
            )
        
        for key, value in todo_data.items():
            setattr(todo, key, value)
        
        db.commit()
        return todo

    @staticmethod
    def delete_todo(db: Session, todo_id: int):
        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Todo not found.'
            )
        
        db.delete(todo)
        db.commit()