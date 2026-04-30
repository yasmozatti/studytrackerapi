import os
import uuid
import aiofiles
from fastapi import HTTPException, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.db.models.course import Course
from app.db.models.tag import Tag
from app.schemas.course import CourseCreate, CourseUpdate
from app.core.config import settings


async def _get_or_create_tags(db: AsyncSession, tag_names: list[str]) -> list[Tag]:
    tags = []
    for name in tag_names:
        result = await db.execute(select(Tag).where(Tag.name == name.lower()))
        tag = result.scalar_one_or_none()
        if not tag:
            tag = Tag(name=name.lower())
            db.add(tag)
            await db.flush()
        tags.append(tag)
    return tags


async def _load_course(db: AsyncSession, course_id: int, owner_id: int) -> Course:
    result = await db.execute(
        select(Course)
        .options(selectinload(Course.tags))
        .where(Course.id == course_id, Course.owner_id == owner_id)
    )
    course = result.scalar_one_or_none()
    if not course:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return course


async def create_course(db: AsyncSession, data: CourseCreate, owner_id: int) -> Course:
    course = Course(title=data.title, source=data.source, owner_id=owner_id)
    course.tags = await _get_or_create_tags(db, data.tags)
    db.add(course)
    await db.commit()
    await db.refresh(course)
    return course


async def get_courses(
    db: AsyncSession,
    owner_id: int,
    status: str | None = None,
    tag: str | None = None,
) -> list[Course]:
    query = (
        select(Course)
        .options(selectinload(Course.tags))
        .where(Course.owner_id == owner_id)
    )
    if status:
        query = query.where(Course.status == status)
    if tag:
        query = query.join(Course.tags).where(Tag.name == tag.lower())
    result = await db.execute(query)
    return result.scalars().all()


async def get_course(db: AsyncSession, course_id: int, owner_id: int) -> Course:
    return await _load_course(db, course_id, owner_id)


async def update_course(
    db: AsyncSession, course_id: int, data: CourseUpdate, owner_id: int
) -> Course:
    course = await _load_course(db, course_id, owner_id)
    if data.title is not None:
        course.title = data.title
    if data.status is not None:
        course.status = data.status
    if data.tags is not None:
        course.tags = await _get_or_create_tags(db, data.tags)
    await db.commit()
    await db.refresh(course)
    return course


async def delete_course(db: AsyncSession, course_id: int, owner_id: int) -> None:
    course = await _load_course(db, course_id, owner_id)
    await db.delete(course)
    await db.commit()


async def attach_pdf(
    db: AsyncSession, course_id: int, file: UploadFile, owner_id: int
) -> Course:
    course = await _load_course(db, course_id, owner_id)
    filename = f"{uuid.uuid4()}_{file.filename}"
    filepath = os.path.join(settings.UPLOAD_DIR, filename)
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    async with aiofiles.open(filepath, "wb") as f:
        content = await file.read()
        await f.write(content)
    course.pdf_path = filepath
    await db.commit()
    await db.refresh(course)
    return course
