from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

# Pydantic Model
class Note(BaseModel):
    id: int
    title: str
    content: str

# In-memory database
fake_notes_db = []

# Add a Note
@app.post("/notes/")
def add_note(note: Note):
    fake_notes_db.append(note)
    return {"message": "Note added successfully"}

# Get All Notes or Search by Title
@app.get("/notes/")
def get_notes(title: str | None = Query(default=None)):
    if title is None:
        return fake_notes_db

    result = []

    for note in fake_notes_db:
        if note.title.lower() == title.lower():
            result.append(note)

    return result

# Update a Note
@app.put("/notes/{note_id}")
def update_note(note_id: int, updated_note: Note):
    for index, note in enumerate(fake_notes_db):
        if note.id == note_id:
            fake_notes_db[index] = updated_note
            return {"message": "Note updated successfully"}

    raise HTTPException(status_code=404, detail="Note not found")

# Delete a Note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in fake_notes_db:
        if note.id == note_id:
            fake_notes_db.remove(note)
            return {"message": "Note deleted successfully"}

    raise HTTPException(status_code=404, detail="Note not found")