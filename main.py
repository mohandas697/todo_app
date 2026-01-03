from fastapi import FastAPI, Depends, HTTPException
from schemas import TodoCreate, TodoUpdate, Todo as TodoSchema
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Todo
from typing import List

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create Todo
@app.post("/todos/add", response_model=TodoSchema)
def create_todo(todo:TodoCreate, db:Session = Depends(get_db)):
    create_todo = Todo(**todo.model_dump())
    db.add(create_todo)
    db.commit()
    db.refresh(create_todo)
    return create_todo

# Get all Todo
@app.get("/todos/", response_model=List[TodoSchema])
def get_all_todos(db:Session = Depends(get_db)):
    get_todo = db.query(Todo).all()
    return get_todo

# Get single todo
@app.get("/todos/{id}", response_model=TodoSchema)
def get_single_todo(id:int, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# Update todo
@app.put("/todo/{id}", response_model=TodoSchema)
def update_todo(id:int, todo_update:TodoUpdate, db:Session = Depends(get_db)):
    todo = db.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in todo_update.model_dump(exclude_unset=True).items():
        setattr(todo, key, value)
    
    db.commit()
    db.refresh(todo)
    return todo
    
# Delete todo
@app.delete("/todo/{id}")
def delete_todo(id:int, db:Session = Depends(get_db)):
    todo = db.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message": "Data is deleted successfully..!"}