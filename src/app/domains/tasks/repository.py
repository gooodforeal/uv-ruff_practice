from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import (
    OperationalError,
    DatabaseError as SQLDatabaseError,
    SQLAlchemyError,
)

from src.app.core.base_repository import BaseRepository
from src.app.domains.tasks.models import Task
from src.app.core.exceptions import DatabaseError, DatabaseConnectionError


class TaskRepository(BaseRepository[Task]):
    def __init__(self, session: AsyncSession):
        super().__init__(Task, session)

    async def get_by_title(self, title: str) -> Optional[Task]:
        try:
            result = await self.session.execute(select(Task).where(Task.title == title))
            return result.scalar_one_or_none()
        except OperationalError as e:
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            raise DatabaseError(f"Database operation failed: {str(e)}")
