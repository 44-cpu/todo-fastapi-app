from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

import crud, schemas
from database import get_db

router = APIRouter(prefix="/todos", tags=["todos"])


# ✅ Get all todos
@router.get("/", response_model=List[schemas.Todo])
def read_todos(db: Session = Depends(get_db)):
    return crud.get_todos(db)


# ✅ Add a single todo
@router.post("/", response_model=schemas.Todo)
def add_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, todo)


# ✅ Update a todo
@router.put("/{todo_id}", response_model=schemas.Todo)
def update_todo(todo_id: int, completed: bool, db: Session = Depends(get_db)):
    return crud.update_todo(db, todo_id, completed)



@router.delete("/{todo_id}")
def remove_todo(todo_id: int, db: Session = Depends(get_db)):
    crud.delete_todo(db, todo_id)
    return {"message": "Todo deleted"}
