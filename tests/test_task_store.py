"""Unit tests for the TaskStore service."""

import pytest

from src.models.task import TaskStatus
from src.services.task_store import TaskStore


@pytest.fixture
def store() -> TaskStore:
    """Create a fresh TaskStore for each test."""
    return TaskStore()


# --- Add tests ---


def test_add_returns_task_with_correct_id(store: TaskStore) -> None:
    """Adding a task returns a Task with ID 1."""
    task = store.add("Buy groceries", "Milk, eggs")
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs"
    assert task.status == TaskStatus.INCOMPLETE


def test_add_sequential_ids(store: TaskStore) -> None:
    """Tasks get sequential IDs starting from 1."""
    task1 = store.add("Task 1")
    task2 = store.add("Task 2")
    task3 = store.add("Task 3")
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3


def test_add_empty_description(store: TaskStore) -> None:
    """Adding a task without description defaults to empty string."""
    task = store.add("Test task")
    assert task.description == ""


def test_add_empty_title_raises(store: TaskStore) -> None:
    """Adding a task with empty title raises ValueError."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        store.add("")


def test_add_whitespace_only_title_raises(store: TaskStore) -> None:
    """Adding a task with whitespace-only title raises ValueError."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        store.add("   ")


def test_add_strips_title_whitespace(store: TaskStore) -> None:
    """Title whitespace is stripped on add."""
    task = store.add("  Buy groceries  ")
    assert task.title == "Buy groceries"


# --- Get tests ---


def test_get_existing_task(store: TaskStore) -> None:
    """Getting an existing task returns it."""
    store.add("Test task")
    task = store.get(1)
    assert task is not None
    assert task.title == "Test task"


def test_get_nonexistent_task(store: TaskStore) -> None:
    """Getting a nonexistent task returns None."""
    assert store.get(99) is None


# --- List all tests ---


def test_list_all_empty(store: TaskStore) -> None:
    """Listing tasks from empty store returns empty list."""
    assert store.list_all() == []


def test_list_all_with_tasks(store: TaskStore) -> None:
    """Listing tasks returns all tasks in insertion order."""
    store.add("Task 1")
    store.add("Task 2")
    tasks = store.list_all()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"


def test_list_all_returns_copy(store: TaskStore) -> None:
    """Listing tasks returns a copy, not the internal list."""
    store.add("Task 1")
    tasks = store.list_all()
    tasks.clear()
    assert len(store.list_all()) == 1


# --- Update tests ---


def test_update_title_only(store: TaskStore) -> None:
    """Updating only the title preserves description."""
    store.add("Old title", "Description")
    task = store.update(1, title="New title")
    assert task.title == "New title"
    assert task.description == "Description"


def test_update_description_only(store: TaskStore) -> None:
    """Updating only the description preserves title."""
    store.add("Title", "Old desc")
    task = store.update(1, description="New desc")
    assert task.title == "Title"
    assert task.description == "New desc"


def test_update_both_fields(store: TaskStore) -> None:
    """Updating both title and description works."""
    store.add("Old title", "Old desc")
    task = store.update(1, title="New title", description="New desc")
    assert task.title == "New title"
    assert task.description == "New desc"


def test_update_nonexistent_raises(store: TaskStore) -> None:
    """Updating a nonexistent task raises ValueError."""
    with pytest.raises(ValueError, match="Task with ID 99 not found"):
        store.update(99, title="New title")


def test_update_empty_title_raises(store: TaskStore) -> None:
    """Updating with empty title raises ValueError."""
    store.add("Original")
    with pytest.raises(ValueError, match="Title cannot be empty"):
        store.update(1, title="")


def test_update_whitespace_title_raises(store: TaskStore) -> None:
    """Updating with whitespace-only title raises ValueError."""
    store.add("Original")
    with pytest.raises(ValueError, match="Title cannot be empty"):
        store.update(1, title="   ")


def test_update_strips_title_whitespace(store: TaskStore) -> None:
    """Updated title whitespace is stripped."""
    store.add("Original")
    task = store.update(1, title="  New title  ")
    assert task.title == "New title"


# --- Delete tests ---


def test_delete_existing_task(store: TaskStore) -> None:
    """Deleting an existing task removes it from the store."""
    store.add("Task to delete")
    deleted = store.delete(1)
    assert deleted.title == "Task to delete"
    assert store.get(1) is None
    assert len(store.list_all()) == 0


def test_delete_nonexistent_raises(store: TaskStore) -> None:
    """Deleting a nonexistent task raises ValueError."""
    with pytest.raises(ValueError, match="Task with ID 99 not found"):
        store.delete(99)


def test_delete_ids_not_reused(store: TaskStore) -> None:
    """Deleted task IDs are never reused."""
    store.add("Task 1")
    store.add("Task 2")
    store.delete(1)
    task3 = store.add("Task 3")
    assert task3.id == 3


# --- Toggle tests ---


def test_toggle_incomplete_to_complete(store: TaskStore) -> None:
    """Toggling an incomplete task marks it complete."""
    store.add("Test task")
    task = store.toggle(1)
    assert task.status == TaskStatus.COMPLETE


def test_toggle_complete_to_incomplete(store: TaskStore) -> None:
    """Toggling a complete task marks it incomplete."""
    store.add("Test task")
    store.toggle(1)
    task = store.toggle(1)
    assert task.status == TaskStatus.INCOMPLETE


def test_toggle_nonexistent_raises(store: TaskStore) -> None:
    """Toggling a nonexistent task raises ValueError."""
    with pytest.raises(ValueError, match="Task with ID 99 not found"):
        store.toggle(99)
