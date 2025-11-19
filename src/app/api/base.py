from fastapi import APIRouter
from src.app.core.schemas import StandardResponse

router = APIRouter()


@router.get("/", response_model=StandardResponse[str])
async def root() -> StandardResponse[str]:
    return StandardResponse(data="API is running")


@router.get("/health", response_model=StandardResponse[str])
async def health() -> StandardResponse[str]:
    return StandardResponse(data="OK")
