from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.db.models.note import Note
from app.schemas.note import NoteCreate, NoteUpdate


async def create_note(db: AsyncSession, course_id: int, data: NoteCreate) -> Note:
    note = Note(title=data.title, content=data.content, course_id=course_id)
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note


async def get_notes(db: AsyncSession, course_id: int) -> list[Note]:
    result = await db.execute(select(Note).where(Note.course_id == course_id))
    return result.scalars().all()


async def update_note(db: AsyncSession, note_id: int, data: NoteUpdate) -> Note:
    result = await db.execute(select(Note).where(Note.id == note_id))
    note = result.scalar_one_or_none()
    if not note:
        raise HTTPException(status_code=404, detail="Anotação não encontrada")
    if data.title is not None:
        note.title = data.title
    if data.content is not None:
        note.content = data.content
    await db.commit()
    await db.refresh(note)
    return note


async def delete_note(db: AsyncSession, note_id: int) -> None:
    result = await db.execute(select(Note).where(Note.id == note_id))
    note = result.scalar_one_or_none()
    if not note:
        raise HTTPException(status_code=404, detail="Anotação não encontrada")
    await db.delete(note)
    await db.commit()
