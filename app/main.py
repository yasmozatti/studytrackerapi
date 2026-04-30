from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router
from app.core.config import settings
import os

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

app = FastAPI(title="StudyTracker API", version="1.0.0",
              description="Gerencie seus cursos, anotações e progresso de estudos")

app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

app.include_router(api_router, prefix="/api/v1")