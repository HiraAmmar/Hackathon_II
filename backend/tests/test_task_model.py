"""Tests for the Task SQLModel."""

from src.models.task import Task


def test_task_default_values() -> None:
    """Task should have sensible defaults for optional fields."""
    task = Task(title="Test task")
    assert task.title == "Test task"
    assert task.description == ""
    assert task.status == "incomplete"
    assert task.priority == "medium"
    assert task.tags == []
    assert task.due_date is None
    assert task.created_at is not None
    assert task.updated_at is not None


def test_task_with_all_fields() -> None:
    """Task should accept all fields."""
    from datetime import date, datetime, timezone

    task = Task(
        title="Full task",
        description="A detailed description",
        status="complete",
        priority="high",
        tags=["work", "urgent"],
        due_date=date(2026, 3, 15),
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    assert task.title == "Full task"
    assert task.description == "A detailed description"
    assert task.status == "complete"
    assert task.priority == "high"
    assert task.tags == ["work", "urgent"]
    assert task.due_date == date(2026, 3, 15)


def test_task_status_values() -> None:
    """Task status should accept both valid values."""
    incomplete = Task(title="A", status="incomplete")
    complete = Task(title="B", status="complete")
    assert incomplete.status == "incomplete"
    assert complete.status == "complete"


def test_task_priority_values() -> None:
    """Task priority should accept all three valid values."""
    high = Task(title="A", priority="high")
    medium = Task(title="B", priority="medium")
    low = Task(title="C", priority="low")
    assert high.priority == "high"
    assert medium.priority == "medium"
    assert low.priority == "low"


def test_task_empty_tags() -> None:
    """Task with no tags should have empty list."""
    task = Task(title="No tags")
    assert task.tags == []


def test_task_timestamps_auto_set() -> None:
    """Task should auto-set created_at and updated_at."""
    from datetime import datetime, timezone

    before = datetime.now(timezone.utc)
    task = Task(title="Timestamped")
    after = datetime.now(timezone.utc)

    assert before <= task.created_at <= after
    assert before <= task.updated_at <= after
