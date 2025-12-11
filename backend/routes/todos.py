from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import uuid
from datetime import datetime
from utils.file_manager import read_json, write_json, ensure_file_exists
from utils.validators import validate_not_empty, validate_string

router = APIRouter()

class Todo(BaseModel):
    id: str
    content: str
    completed: bool
    timestamp: str

class TodoCreate(BaseModel):
    content: str

TODOS_FILE = "data/todos.json"

ensure_file_exists(TODOS_FILE, [])

@router.get("/", response_model=List[Todo])
def get_todos(filter: str = "all"):
    todos = read_json(TODOS_FILE)
    if filter == "pending":
        todos = [t for t in todos if not t["completed"]]
    elif filter == "completed":
        todos = [t for t in todos if t["completed"]]
    return todos

@router.post("/add", response_model=Todo)
def add_todo(todo: TodoCreate):
    validate_not_empty(todo.content, "content")
    validate_string(todo.content, "content")
    
    todos = read_json(TODOS_FILE)
    new_todo = Todo(
        id=str(uuid.uuid4()),
        content=todo.content,
        completed=False,
        timestamp=datetime.now().isoformat()
    )
    todos.append(new_todo.dict())
    write_json(TODOS_FILE, todos)
    return new_todo

@router.patch("/complete/{todo_id}")
def complete_todo(todo_id: str):
    todos = read_json(TODOS_FILE)
    for i, t in enumerate(todos):
        if t["id"] == todo_id:
            todos[i]["completed"] = not t["completed"]  # Toggle
            write_json(TODOS_FILE, todos)
            return {"message": "Todo updated"}
    raise HTTPException(status_code=404, detail="Todo not found")

@router.delete("/delete/{todo_id}")
def delete_todo(todo_id: str):
    todos = read_json(TODOS_FILE)
    todos = [t for t in todos if t["id"] != todo_id]
    write_json(TODOS_FILE, todos)
    return {"message": "Todo deleted"}