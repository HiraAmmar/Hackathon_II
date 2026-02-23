"""FastAPI route handlers for task CRUD operations."""

from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, field_validator
from sqlmodel import Session

from src.db.connection import get_session
from src.services import task_service

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


# --- Request/Response Models ---


class TaskCreate(BaseModel):
    """Request body for creating a task."""

    title: str
    description: str = ""
    priority: str = "medium"
    tags: list[str] = []
    due_date: str | None = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v

    @field_validator("priority")
    @classmethod
    def priority_must_be_valid(cls, v: str) -> str:
        if v not in ("high", "medium", "low"):
            raise ValueError("Priority must be 'high', 'medium', or 'low'")
        return v

    @field_validator("tags")
    @classmethod
    def tags_must_be_valid(cls, v: list[str]) -> list[str]:
        for tag in v:
            if tag.strip() and len(tag.strip()) > 50:
                raise ValueError("Each tag must be 50 characters or fewer")
        return v

    @field_validator("due_date")
    @classmethod
    def due_date_must_be_valid(cls, v: str | None) -> str | None:
        if v is not None:
            try:
                date.fromisoformat(v)
            except ValueError:
                raise ValueError("due_date must be a valid date in YYYY-MM-DD format")
        return v


class TaskUpdate(BaseModel):
    """Request body for updating a task (all fields optional)."""

    title: str | None = None
    description: str | None = None
    priority: str | None = None
    tags: list[str] | None = None
    due_date: str | None = "__unset__"

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str | None) -> str | None:
        if v is not None and not v.strip():
            raise ValueError("Title must not be empty")
        return v

    @field_validator("priority")
    @classmethod
    def priority_must_be_valid(cls, v: str | None) -> str | None:
        if v is not None and v not in ("high", "medium", "low"):
            raise ValueError("Priority must be 'high', 'medium', or 'low'")
        return v

    @field_validator("tags")
    @classmethod
    def tags_must_be_valid(cls, v: list[str] | None) -> list[str] | None:
        if v is not None:
            for tag in v:
                if tag.strip() and len(tag.strip()) > 50:
                    raise ValueError("Each tag must be 50 characters or fewer")
        return v

    @field_validator("due_date")
    @classmethod
    def due_date_must_be_valid(cls, v: str | None) -> str | None:
        if v is not None and v != "__unset__":
            try:
                date.fromisoformat(v)
            except ValueError:
                raise ValueError("due_date must be a valid date in YYYY-MM-DD format")
        return v


# --- Route Handlers ---


@router.get("")
def list_tasks(
    search: str | None = Query(default=None),
    status: str | None = Query(default=None),
    priority: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    sort_by: str = Query(default="created_at"),
    sort_order: str = Query(default="desc"),
    session: Session = Depends(get_session),
) -> list[dict]:
    """List all tasks with optional search, filter, and sort."""
    if sort_by not in ("created_at", "due_date", "priority", "title"):
        raise HTTPException(
            status_code=422, detail="sort_by must be one of: created_at, due_date, priority, title"
        )
    if sort_order not in ("asc", "desc"):
        raise HTTPException(status_code=422, detail="sort_order must be 'asc' or 'desc'")

    tasks = task_service.list_tasks(
        session,
        search=search,
        status=status,
        priority=priority,
        tag=tag,
        sort_by=sort_by,
        sort_order=sort_order,
    )
    return [_task_to_dict(t) for t in tasks]


@router.get("/{task_id}")
def get_task(task_id: int, session: Session = Depends(get_session)) -> dict:
    """Get a single task by ID."""
    task = task_service.get_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return _task_to_dict(task)


@router.post("", status_code=201)
def create_task(body: TaskCreate, session: Session = Depends(get_session)) -> dict:
    """Create a new task."""
    task = task_service.create_task(
        session,
        title=body.title,
        description=body.description,
        priority=body.priority,
        tags=body.tags,
        due_date=body.due_date,
    )
    return _task_to_dict(task)


@router.patch("/{task_id}")
def update_task(task_id: int, body: TaskUpdate, session: Session = Depends(get_session)) -> dict:
    """Update specific fields of an existing task."""
    task = task_service.update_task(
        session,
        task_id,
        title=body.title,
        description=body.description,
        priority=body.priority,
        tags=body.tags,
        due_date=body.due_date,
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return _task_to_dict(task)


@router.delete("/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)) -> dict:
    """Delete a task by ID."""
    task = task_service.delete_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted", "task": _task_to_dict(task)}


@router.patch("/{task_id}/toggle")
def toggle_task(task_id: int, session: Session = Depends(get_session)) -> dict:
    """Toggle task status between incomplete and complete."""
    task = task_service.toggle_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return _task_to_dict(task)


def _task_to_dict(task) -> dict:
    """Convert a Task model to a JSON-serializable dict."""
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "tags": task.tags if task.tags else [],
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "created_at": task.created_at.isoformat() if task.created_at else None,
        "updated_at": task.updated_at.isoformat() if task.updated_at else None,
    }
