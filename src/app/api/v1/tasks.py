from typing import List
from fastapi import APIRouter, Depends, status

from src.app.domains.tasks.service import TaskService
from src.app.domains.tasks.schemas import (
    TaskCreate,
    TaskUpdate,
    TaskResponse,
)
from src.app.domains.tasks.dependencies import get_task_service
from src.app.core.schemas import StandardResponse

router = APIRouter()


@router.get(
    "/",
    response_model=StandardResponse[List[TaskResponse]],
    status_code=status.HTTP_200_OK,
)
async def get_tasks(
    skip: int = 0, limit: int = 100, service: TaskService = Depends(get_task_service)
) -> StandardResponse[List[TaskResponse]]:
    tasks = await service.get_all_tasks(skip=skip, limit=limit)
    return StandardResponse(data=[TaskResponse.model_validate(task) for task in tasks])


@router.get(
    "/{task_id}",
    response_model=StandardResponse[TaskResponse],
    status_code=status.HTTP_200_OK,
)
async def get_task(
    task_id: int, service: TaskService = Depends(get_task_service)
) -> StandardResponse[TaskResponse]:
    task = await service.get_task_by_id(task_id)
    return StandardResponse(data=TaskResponse.model_validate(task))


@router.post(
    "/",
    response_model=StandardResponse[TaskResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
    task_data: TaskCreate, service: TaskService = Depends(get_task_service)
) -> StandardResponse[TaskResponse]:
    task = await service.create_task(task_data)
    return StandardResponse(
        data=TaskResponse.model_validate(task), message="Task created successfully"
    )


@router.put(
    "/{task_id}",
    response_model=StandardResponse[TaskResponse],
    status_code=status.HTTP_200_OK,
)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    service: TaskService = Depends(get_task_service),
) -> StandardResponse[TaskResponse]:
    task = await service.update_task(task_id, task_data)
    return StandardResponse(
        data=TaskResponse.model_validate(task), message="Task updated successfully"
    )


@router.delete(
    "/{task_id}", response_model=StandardResponse[None], status_code=status.HTTP_200_OK
)
async def delete_task(
    task_id: int, service: TaskService = Depends(get_task_service)
) -> StandardResponse[None]:
    await service.delete_task(task_id)
    return StandardResponse(data=None, message="Task deleted successfully")
