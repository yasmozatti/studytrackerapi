from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.session import get_db
from app.core.dependencies import get_current_user
from app.db.models.user import User
from app.db.models.course import Course, CourseStatus

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
async def get_dashboard(db: AsyncSession = Depends(get_db),
                        current_user: User = Depends(get_current_user)):
    result = await db.execute(
        select(Course.status, func.count(Course.id))
        .where(Course.owner_id == current_user.id)
        .group_by(Course.status)
    )
    counts = {row[0]: row[1] for row in result.all()}
    total = sum(counts.values())
    concluidos = counts.get(CourseStatus.concluido, 0)
    return {
        "total": total,
        "nao_iniciado": counts.get(CourseStatus.nao_iniciado, 0),
        "cursando": counts.get(CourseStatus.cursando, 0),
        "concluido": concluidos,
        "progresso_percentual": round((concluidos / total * 100), 1) if total else 0.0,
    }