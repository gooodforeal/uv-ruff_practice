from typing import List, Optional
from src.app.domains.tasks.repository import TaskRepository
from src.app.domains.tasks.schemas import TaskCreate, TaskUpdate
from src.app.domains.tasks.models import Task
from src.app.core.exceptions import NotFoundError


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    async def get_task_by_id(self, task_id: int) -> Task:
        task = await self.repository.get_by_id(task_id)
        if not task:
            raise NotFoundError(f"Task with id {task_id} not found")
        return task

    async def get_all_tasks(
        self, skip: int = 0, limit: int = 100, order_by: Optional[str] = None
    ) -> List[Task]:
        return await self.repository.get_all(skip=skip, limit=limit, order_by=order_by)

    async def create_task(self, task_data: TaskCreate) -> Task:
        return await self.repository.create(**task_data.model_dump())

    async def update_task(self, task_id: int, task_data: TaskUpdate) -> Task:
        await self.get_task_by_id(task_id)
        update_data = task_data.model_dump(exclude_unset=True)
        updated_task = await self.repository.update(task_id, **update_data)
        if not updated_task:
            raise NotFoundError(f"Task with id {task_id} not found")
        return updated_task

    async def delete_task(self, task_id: int) -> bool:
        await self.get_task_by_id(task_id)
        return await self.repository.delete(task_id)
