from fastapi import FastAPI
from sqlalchemy.exc import SQLAlchemyError

from src.app.api import base
from src.app.api.v1 import router as v1_router
from src.app.core.lifespan import lifespan
from src.app.core.middleware import setup_cors
from src.app.core.exceptions import (
    NotFoundError,
    BadRequestError,
    DatabaseError,
    IntegrityError,
    DatabaseConnectionError,
)
from src.app.core.exception_handlers import (
    database_error_handler,
    integrity_error_handler,
    database_connection_error_handler,
    sqlalchemy_error_handler,
    not_found_error_handler,
    bad_request_error_handler,
)

app = FastAPI(
    title="Tasks API",
    description="CRUD API for tasks",
    version="1.0.0",
    lifespan=lifespan,
)

setup_cors(app)

# Регистрация обработчиков исключений
app.add_exception_handler(DatabaseError, database_error_handler)
app.add_exception_handler(IntegrityError, integrity_error_handler)
app.add_exception_handler(DatabaseConnectionError, database_connection_error_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)
app.add_exception_handler(NotFoundError, not_found_error_handler)
app.add_exception_handler(BadRequestError, bad_request_error_handler)

app.include_router(base.router)
app.include_router(v1_router)
