from typing import Generic, TypeVar, Type, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from sqlalchemy.exc import (
    IntegrityError as SQLIntegrityError,
    OperationalError,
    DatabaseError as SQLDatabaseError,
    SQLAlchemyError,
)

from src.app.core.base_model import BaseModel
from src.app.core.exceptions import (
    DatabaseError,
    IntegrityError,
    DatabaseConnectionError,
)

ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType], session: AsyncSession):
        self.model = model
        self.session = session

    async def get_by_id(self, id: int) -> Optional[ModelType]:
        try:
            result = await self.session.execute(
                select(self.model).where(self.model.id == id)
            )
            return result.scalar_one_or_none()
        except OperationalError as e:
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            raise DatabaseError(f"Database operation failed: {str(e)}")

    async def get_all(
        self, skip: int = 0, limit: int = 100, order_by: Optional[str] = None
    ) -> List[ModelType]:
        try:
            query = select(self.model)

            if order_by:
                order_column = getattr(self.model, order_by, None)
                if order_column:
                    query = query.order_by(order_column)

            query = query.offset(skip).limit(limit)
            result = await self.session.execute(query)
            return list(result.scalars().all())
        except OperationalError as e:
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            raise DatabaseError(f"Database operation failed: {str(e)}")

    async def create(self, **kwargs) -> ModelType:
        try:
            instance = self.model(**kwargs)
            self.session.add(instance)
            await self.session.commit()
            await self.session.refresh(instance)
            return instance
        except SQLIntegrityError as e:
            await self.session.rollback()
            error_msg = str(e.orig) if hasattr(e, "orig") else str(e)
            if "unique" in error_msg.lower() or "duplicate" in error_msg.lower():
                raise IntegrityError(f"Duplicate entry: {error_msg}")
            raise IntegrityError(f"Data integrity violation: {error_msg}")
        except OperationalError as e:
            await self.session.rollback()
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database operation failed: {str(e)}")

    async def update(self, id: int, **kwargs) -> Optional[ModelType]:
        try:
            await self.session.execute(
                update(self.model).where(self.model.id == id).values(**kwargs)
            )
            await self.session.commit()
            return await self.get_by_id(id)
        except SQLIntegrityError as e:
            await self.session.rollback()
            error_msg = str(e.orig) if hasattr(e, "orig") else str(e)
            if "unique" in error_msg.lower() or "duplicate" in error_msg.lower():
                raise IntegrityError(f"Duplicate entry: {error_msg}")
            raise IntegrityError(f"Data integrity violation: {error_msg}")
        except OperationalError as e:
            await self.session.rollback()
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database operation failed: {str(e)}")

    async def delete(self, id: int) -> bool:
        try:
            result = await self.session.execute(
                delete(self.model).where(self.model.id == id)
            )
            await self.session.commit()
            return result.rowcount > 0
        except SQLIntegrityError as e:
            await self.session.rollback()
            error_msg = str(e.orig) if hasattr(e, "orig") else str(e)
            if "foreign key" in error_msg.lower():
                raise IntegrityError(
                    "Cannot delete: resource is referenced by other records"
                )
            raise IntegrityError(f"Data integrity violation: {error_msg}")
        except OperationalError as e:
            await self.session.rollback()
            raise DatabaseConnectionError(f"Database connection error: {str(e)}")
        except SQLDatabaseError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database error: {str(e)}")
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise DatabaseError(f"Database operation failed: {str(e)}")
