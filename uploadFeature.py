from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI()

fake_notes_db = []

@app.post("/notes/")
async def add_note(
    id: int,
    title: str,
    content: str,
    attachment: UploadFile = File(...)
):

    file_data = await attachment.read()

    note = {
        "id": id,
        "title": title,
        "content": content,
        "filename": attachment.filename,
        "file_type": attachment.content_type,
        "file_size": len(file_data)
    }

    fake_notes_db.append(note)

    return {
        "message": "Note with attachment added successfully.",
        "note": note
    }


@app.get("/notes/")
def get_notes():

    if not fake_notes_db:
        raise HTTPException(
            status_code=404,
            detail="No notes available."
        )

    return fake_notes_db