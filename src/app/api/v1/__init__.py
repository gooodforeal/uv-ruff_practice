from fastapi import APIRouter
from src.app.api.v1 import tasks

router = APIRouter(prefix="/v1")

router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
