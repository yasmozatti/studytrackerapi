from fastapi import APIRouter
from app.api.v1.routes import auth, courses, notes, dashboard

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(courses.router)
api_router.include_router(notes.router)
api_router.include_router(dashboard.router)