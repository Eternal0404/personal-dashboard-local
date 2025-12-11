from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import uuid
from datetime import datetime
from utils.file_manager import read_json, write_json, ensure_file_exists
from utils.validators import validate_not_empty, validate_string

router = APIRouter()

class Note(BaseModel):
    id: str
    title: str
    content: str
    timestamp: str

class NoteCreate(BaseModel):
    title: str
    content: str

NOTES_FILE = "data/notes.json"

ensure_file_exists(NOTES_FILE, [])

@router.get("/", response_model=List[Note])
def get_notes():
    return read_json(NOTES_FILE)

@router.post("/add", response_model=Note)
def add_note(note: NoteCreate):
    validate_not_empty(note.title, "title")
    validate_string(note.title, "title")
    validate_not_empty(note.content, "content")
    validate_string(note.content, "content")
    
    notes = read_json(NOTES_FILE)
    new_note = Note(
        id=str(uuid.uuid4()),
        title=note.title,
        content=note.content,
        timestamp=datetime.now().isoformat()
    )
    notes.append(new_note.dict())
    write_json(NOTES_FILE, notes)
    return new_note

@router.put("/edit", response_model=Note)
def edit_note(note: Note):
    validate_not_empty(note.title, "title")
    validate_string(note.title, "title")
    validate_not_empty(note.content, "content")
    validate_string(note.content, "content")
    
    notes = read_json(NOTES_FILE)
    for i, n in enumerate(notes):
        if n["id"] == note.id:
            notes[i] = note.dict()
            write_json(NOTES_FILE, notes)
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@router.delete("/delete/{note_id}")
def delete_note(note_id: str):
    notes = read_json(NOTES_FILE)
    notes = [n for n in notes if n["id"] != note_id]
    write_json(NOTES_FILE, notes)
    return {"message": "Note deleted"}