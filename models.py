from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class Status(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, max_length=1000, description="Task description")
    priority: Priority = Field(Priority.medium, description="Task priority level")
    status: Status = Field(Status.pending, description="Current status of the task")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Build REST API",
                "description": "Create a FastAPI-based task management API",
                "priority": "high",
                "status": "in_progress"
            }
        }


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    priority: Optional[Priority] = None
    status: Optional[Status] = None

    class Config:
        json_schema_extra = {
            "example": {
                "status": "completed",
                "priority": "low"
            }
        }


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    priority: Priority
    status: Status
    created_at: str
    updated_at: str
