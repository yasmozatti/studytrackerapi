from pydantic import BaseModel
from app.db.models.course import CourseStatus, CourseSource

class CourseCreate(BaseModel):
    title: str
    source: CourseSource
    tags: list[str] = []

class CourseUpdate(BaseModel):
    title: str | None = None
    status: CourseStatus | None = None
    tags: list[str] | None = None

class CourseRead(BaseModel):
    id: int
    title: str
    source: CourseSource
    status: CourseStatus
    pdf_path: str | None
    tags: list[str] = []

    model_config = {"from_attributes": True}