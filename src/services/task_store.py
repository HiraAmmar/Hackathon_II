"""In-memory task storage service for the Evolution of Todo application."""

from src.models.task import Task, TaskStatus


class TaskStore:
    """Manages a collection of Task objects in memory.

    Provides CRUD operations and status toggling for tasks.
    IDs are sequential integers starting from 1 and are never reused.
    """

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """Add a new task with the given title and description.

        Args:
            title: Non-empty, non-whitespace-only task title.
            description: Optional task description.

        Returns:
            The newly created Task with an assigned ID.

        Raises:
            ValueError: If title is empty or whitespace-only.
        """
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        task = Task(id=self._next_id, title=title.strip(), description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task | None:
        """Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def list_all(self) -> list[Task]:
        """Return all tasks in the store.

        Returns:
            A list of all Task objects, in insertion order.
        """
        return list(self._tasks)

    def update(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update.
            title: New title (None to keep current). Must not be empty/whitespace-only.
            description: New description (None to keep current).

        Returns:
            The updated Task.

        Raises:
            ValueError: If task not found or new title is empty/whitespace-only.
        """
        task = self.get(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found.")
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            task.title = title.strip()
        if description is not None:
            task.description = description
        return task

    def delete(self, task_id: int) -> Task:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            The deleted Task.

        Raises:
            ValueError: If task not found.
        """
        task = self.get(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found.")
        self._tasks.remove(task)
        return task

    def toggle(self, task_id: int) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The toggled Task.

        Raises:
            ValueError: If task not found.
        """
        task = self.get(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found.")
        if task.status == TaskStatus.INCOMPLETE:
            task.status = TaskStatus.COMPLETE
        else:
            task.status = TaskStatus.INCOMPLETE
        return task
