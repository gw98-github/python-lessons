from fastapi import APIRouter, status, Header, HTTPException, Depends
from storage.memory import notes
from uuid import uuid4
from pydantic import BaseModel
from dependencies.auth import get_current_user

router = APIRouter(prefix="/notes")

class CreateNote(BaseModel):
    text: str

@router.post("", status_code=status.HTTP_201_CREATED)
def post_notes(notes_data: CreateNote, user_id = Depends(get_current_user)):
    note_id = str(uuid4())

    notes[note_id] = {
        "note_id": note_id,
        "text": notes_data.text,
        "user_id": user_id
    }

    return {"note_id": note_id}


@router.get("")
def get_notes(user_id = Depends(get_current_user)):
    user_notes = {
        note_id: note
        for note_id, note in notes.items()
        if note["user_id"] == user_id
    }

    return user_notes


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: str, user_id = Depends(get_current_user)):
    note = notes.get(note_id)

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found.")

    if note["user_id"] != user_id:
        raise HTTPException(status_code=403, detail="Forbidden.")

    del notes[note_id]

