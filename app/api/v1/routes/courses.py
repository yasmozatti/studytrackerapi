from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.dependencies import get_current_user
from app.db.models.user import User
from app.schemas.course import CourseCreate, CourseUpdate, CourseRead
from crud.course import (create_course, get_courses, get_course,
                              update_course, delete_course, attach_pdf)

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseRead, status_code=201)
async def create(body: CourseCreate, db: AsyncSession = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    return await create_course(db, body, current_user.id)

@router.get("/", response_model=list[CourseRead])
async def list_courses(status: str | None = None, tag: str | None = None,
                       db: AsyncSession = Depends(get_db),
                       current_user: User = Depends(get_current_user)):
    return await get_courses(db, current_user.id, status=status, tag=tag)

@router.patch("/{course_id}", response_model=CourseRead)
async def update(course_id: int, body: CourseUpdate,
                 db: AsyncSession = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    return await update_course(db, course_id, body, current_user.id)

@router.delete("/{course_id}", status_code=204)
async def delete(course_id: int, db: AsyncSession = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    await delete_course(db, course_id, current_user.id)

@router.post("/{course_id}/upload-pdf", response_model=CourseRead)
async def upload_pdf(course_id: int, file: UploadFile = File(...),
                     db: AsyncSession = Depends(get_db),
                     current_user: User = Depends(get_current_user)):
    if file.content_type != "application/pdf":
        raise HTTPException(400, "Apenas arquivos PDF são aceitos")
    return await attach_pdf(db, course_id, file, current_user.id)