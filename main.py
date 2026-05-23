from fastapi import FastAPI, HTTPException, Query, status
from fastapi.responses import JSONResponse
from typing import Optional

from models import TaskCreate, TaskUpdate, TaskResponse, Status, Priority
from database import db

app = FastAPI(
    title="Task Management API",
    description=(
        "A RESTful API for managing tasks. Supports creating, reading, updating, "
        "and deleting tasks with priority levels and status tracking."
    ),
    version="1.0.0",
    contact={
        "name": "Tanishq Pareek",
        "email": "tanishqpareek@gmail.com",
    },
)


# ── Health Check ──────────────────────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "Task Management API is running"}


# ── Create ────────────────────────────────────────────────────────────────────

@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
    summary="Create a new task",
)
def create_task(task: TaskCreate):
    """
    Create a new task with the following fields:

    - **title**: Required. Short name for the task.
    - **description**: Optional. Detailed description.
    - **priority**: `low` | `medium` | `high` (default: `medium`)
    - **status**: `pending` | `in_progress` | `completed` (default: `pending`)
    """
    return db.create_task(task)


# ── Read All ──────────────────────────────────────────────────────────────────

@app.get(
    "/tasks",
    response_model=list[TaskResponse],
    status_code=status.HTTP_200_OK,
    tags=["Tasks"],
    summary="Get all tasks",
)
def get_tasks(
    status: Optional[Status] = Query(None, description="Filter by status"),
    priority: Optional[Priority] = Query(None, description="Filter by priority"),
):
    """
    Retrieve all tasks. Optionally filter by:

    - **status**: `pending` | `in_progress` | `completed`
    - **priority**: `low` | `medium` | `high`
    """
    return db.get_all_tasks(
        status=status.value if status else None,
        priority=priority.value if priority else None,
    )


# ── Read One ──────────────────────────────────────────────────────────────────

@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK,
    tags=["Tasks"],
    summary="Get a task by ID",
)
def get_task(task_id: int):
    """Retrieve a single task by its ID."""
    task = db.get_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found.",
        )
    return task


# ── Update ────────────────────────────────────────────────────────────────────

@app.patch(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK,
    tags=["Tasks"],
    summary="Update a task",
)
def update_task(task_id: int, update: TaskUpdate):
    """
    Partially update a task. Only the fields you send will be updated.

    - Send only `status` to mark a task complete.
    - Send only `priority` to reprioritize.
    """
    task = db.update_task(task_id, update)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found.",
        )
    return task


# ── Delete ────────────────────────────────────────────────────────────────────

@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_200_OK,
    tags=["Tasks"],
    summary="Delete a task",
)
def delete_task(task_id: int):
    """Permanently delete a task by its ID."""
    deleted = db.delete_task(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found.",
        )
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": f"Task {task_id} deleted successfully."},
    )
