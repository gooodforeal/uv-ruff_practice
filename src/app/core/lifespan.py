from contextlib import asynccontextmanager
from typing import AsyncGenerator

from src.app.core.database import engine


@asynccontextmanager
async def lifespan(app) -> AsyncGenerator[None, None]:
    yield
    await engine.dispose()
