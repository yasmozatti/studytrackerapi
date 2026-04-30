from sqlalchemy import String, Enum, ForeignKey, Table, Column, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
import enum

class CourseStatus(str, enum.Enum):
    nao_iniciado = "nao_iniciado"
    cursando = "cursando"
    concluido = "concluido"

class CourseSource(str, enum.Enum):
    udemy = "Udemy"
    aws_academy = "AWS Academy"
    outro = "Outro"

course_tags = Table(
    "course_tags", Base.metadata,
    Column("course_id", Integer, ForeignKey("courses.id")),
    Column("tag_id", Integer, ForeignKey("tags.id")),
)

class Course(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, index=True)
    source: Mapped[CourseSource]
    status: Mapped[CourseStatus] = mapped_column(default=CourseStatus.nao_iniciado)
    pdf_path: Mapped[str | None] = mapped_column(String, nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    owner: Mapped["User"] = relationship(back_populates="courses")
    tags: Mapped[list["Tag"]] = relationship(secondary=course_tags, back_populates="courses")
    notes: Mapped[list["Note"]] = relationship(back_populates="course", cascade="all, delete")