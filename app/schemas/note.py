from pydantic import BaseModel

class NoteCreate(BaseModel):
    title: str
    content: str

class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None

class NoteRead(BaseModel):
    id: int
    title: str
    content: str
    course_id: int

    model_config = {"from_attributes": True}
