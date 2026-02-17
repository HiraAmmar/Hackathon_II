"""Unit tests for the Task model and TaskStatus enum."""

from src.models.task import Task, TaskStatus


def test_task_status_values() -> None:
    """TaskStatus enum has INCOMPLETE and COMPLETE values."""
    assert TaskStatus.INCOMPLETE.value == "incomplete"
    assert TaskStatus.COMPLETE.value == "complete"


def test_task_creation_with_all_fields() -> None:
    """Task can be created with all fields specified."""
    task = Task(
        id=1,
        title="Buy groceries",
        description="Milk, eggs",
        status=TaskStatus.COMPLETE,
    )
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs"
    assert task.status == TaskStatus.COMPLETE


def test_task_default_description() -> None:
    """Task description defaults to empty string."""
    task = Task(id=1, title="Test task")
    assert task.description == ""


def test_task_default_status() -> None:
    """Task status defaults to INCOMPLETE."""
    task = Task(id=1, title="Test task")
    assert task.status == TaskStatus.INCOMPLETE


def test_task_equality() -> None:
    """Two tasks with same fields are equal."""
    task1 = Task(id=1, title="Test")
    task2 = Task(id=1, title="Test")
    assert task1 == task2


def test_task_inequality() -> None:
    """Two tasks with different fields are not equal."""
    task1 = Task(id=1, title="Test")
    task2 = Task(id=2, title="Test")
    assert task1 != task2
