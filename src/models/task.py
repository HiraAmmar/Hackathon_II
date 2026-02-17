"""Task domain model for the Evolution of Todo application."""

from dataclasses import dataclass, field
from enum import Enum


class TaskStatus(Enum):
    """Represents the completion state of a task."""

    INCOMPLETE = "incomplete"
    COMPLETE = "complete"


@dataclass
class Task:
    """Represents a single to-do item.

    Attributes:
        id: Unique sequential integer identifier.
        title: Non-empty task title.
        description: Optional task description (defaults to empty string).
        status: Completion status (defaults to INCOMPLETE).
    """

    id: int
    title: str
    description: str = ""
    status: TaskStatus = field(default=TaskStatus.INCOMPLETE)
