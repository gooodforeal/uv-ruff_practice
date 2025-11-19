from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Text, Boolean

from src.app.core.base_model import BaseModel


class Task(BaseModel):
    __tablename__ = "tasks"

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
