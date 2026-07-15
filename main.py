from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Study Notes API",
    description="A tiny API for storing and retrieving study notes, built for quick self-hosting via Docker.",
    version="0.1.0",
)


class NoteIn(BaseModel):
    title: str = Field(..., max_length=200)
    body: str
    tags: list[str] = Field(default_factory=list)


class Note(NoteIn):
    id: str
    created_at: datetime


_notes: dict[str, Note] = {}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/notes", response_model=list[Note])
def list_notes(tag: str | None = None, limit: int = 50, offset: int = 0):
    values = list(_notes.values())
    if tag:
        values = [n for n in values if tag in n.tags]
    values = sorted(values, key=lambda n: n.created_at, reverse=True)
    return values[offset : offset + limit]


@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteIn):
    new_note = Note(id=str(uuid4()), created_at=datetime.now(timezone.utc), **note.model_dump())
    _notes[new_note.id] = new_note
    return new_note


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: str):
    note = _notes.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


class NoteUpdate(BaseModel):
    title: str | None = None
    body: str | None = None
    tags: list[str] | None = None


@app.patch("/notes/{note_id}", response_model=Note)
def update_note(note_id: str, update: NoteUpdate):
    note = _notes.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    updated = note.model_copy(update={k: v for k, v in update.model_dump().items() if v is not None})
    _notes[note_id] = updated
    return updated


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: str):
    if note_id not in _notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del _notes[note_id]
