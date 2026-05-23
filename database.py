from datetime import datetime
from typing import Dict, Optional
from models import TaskCreate, TaskUpdate, TaskResponse


class Database:
    def __init__(self):
        self._tasks: Dict[int, dict] = {}
        self._counter: int = 0

    def _now(self) -> str:
        return datetime.utcnow().isoformat() + "Z"

    def create_task(self, task: TaskCreate) -> TaskResponse:
        self._counter += 1
        now = self._now()
        record = {
            "id": self._counter,
            "title": task.title,
            "description": task.description,
            "priority": task.priority,
            "status": task.status,
            "created_at": now,
            "updated_at": now,
        }
        self._tasks[self._counter] = record
        return TaskResponse(**record)

    def get_task(self, task_id: int) -> Optional[TaskResponse]:
        record = self._tasks.get(task_id)
        if not record:
            return None
        return TaskResponse(**record)

    def get_all_tasks(self, status: Optional[str] = None, priority: Optional[str] = None) -> list[TaskResponse]:
        tasks = list(self._tasks.values())
        if status:
            tasks = [t for t in tasks if t["status"] == status]
        if priority:
            tasks = [t for t in tasks if t["priority"] == priority]
        return [TaskResponse(**t) for t in tasks]

    def update_task(self, task_id: int, update: TaskUpdate) -> Optional[TaskResponse]:
        record = self._tasks.get(task_id)
        if not record:
            return None
        update_data = update.model_dump(exclude_unset=True)
        record.update(update_data)
        record["updated_at"] = self._now()
        self._tasks[task_id] = record
        return TaskResponse(**record)

    def delete_task(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    def task_exists(self, task_id: int) -> bool:
        return task_id in self._tasks


# Single shared instance (acts as in-memory DB for the lifetime of the server)
db = Database()
