"""Database-backed task operations."""

from datetime import datetime, timezone

from sqlalchemy import func
from sqlmodel import Session, col, select

from src.models.task import Task


def create_task(
    session: Session,
    title: str,
    description: str = "",
    priority: str = "medium",
    tags: list[str] | None = None,
    due_date: str | None = None,
) -> Task:
    """Create a new task and persist it to the database."""
    from datetime import date as date_type

    clean_tags = _clean_tags(tags or [])
    parsed_due_date = date_type.fromisoformat(due_date) if due_date else None

    task = Task(
        title=title.strip(),
        description=description,
        priority=priority,
        tags=clean_tags,
        due_date=parsed_due_date,
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def get_task(session: Session, task_id: int) -> Task | None:
    """Get a single task by ID."""
    return session.get(Task, task_id)


def list_tasks(
    session: Session,
    search: str | None = None,
    status: str | None = None,
    priority: str | None = None,
    tag: str | None = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
) -> list[Task]:
    """List tasks with optional search, filter, and sort."""
    statement = select(Task)

    if search:
        pattern = f"%{search.lower()}%"
        # Apply func.lower() to columns only; pattern is already lowered in Python
        statement = statement.where(
            func.lower(col(Task.title)).like(pattern)
            | func.lower(col(Task.description)).like(pattern)
        )

    if status:
        statement = statement.where(Task.status == status)

    if priority:
        statement = statement.where(Task.priority == priority)

    if tag:
        # Tags stored as JSON string via JSONList — cast to Text for LIKE matching
        from sqlalchemy import Text, cast

        statement = statement.where(cast(col(Task.tags), Text).like(f'%"{tag}"%'))

    sort_column = _get_sort_column(sort_by)
    if sort_order == "asc":
        statement = statement.order_by(sort_column.asc())
    else:
        statement = statement.order_by(sort_column.desc())

    results = session.exec(statement)
    return list(results.all())


def update_task(
    session: Session,
    task_id: int,
    title: str | None = None,
    description: str | None = None,
    priority: str | None = None,
    tags: list[str] | None = None,
    due_date: str | None = "__unset__",
) -> Task | None:
    """Update specific fields of an existing task."""
    from datetime import date as date_type

    task = session.get(Task, task_id)
    if not task:
        return None

    if title is not None:
        task.title = title.strip()
    if description is not None:
        task.description = description
    if priority is not None:
        task.priority = priority
    if tags is not None:
        task.tags = _clean_tags(tags)
    if due_date != "__unset__":
        task.due_date = date_type.fromisoformat(due_date) if due_date else None

    task.updated_at = datetime.now(timezone.utc)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def delete_task(session: Session, task_id: int) -> Task | None:
    """Delete a task by ID. Returns the deleted task or None."""
    task = session.get(Task, task_id)
    if not task:
        return None
    session.delete(task)
    session.commit()
    return task


def toggle_task(session: Session, task_id: int) -> Task | None:
    """Toggle task status between incomplete and complete."""
    task = session.get(Task, task_id)
    if not task:
        return None

    task.status = "complete" if task.status == "incomplete" else "incomplete"
    task.updated_at = datetime.now(timezone.utc)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def _clean_tags(tags: list[str]) -> list[str]:
    """Filter out empty tags and strip whitespace."""
    return [t.strip() for t in tags if t.strip()]


def _get_sort_column(sort_by: str):
    """Map sort_by string to Task column for ordering."""
    sort_map = {
        "created_at": col(Task.created_at),
        "due_date": col(Task.due_date),
        "priority": col(Task.priority),
        "title": col(Task.title),
    }
    return sort_map.get(sort_by, col(Task.created_at))
