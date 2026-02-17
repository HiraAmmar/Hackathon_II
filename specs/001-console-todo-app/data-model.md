# Data Model: Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

## Entities

### Task

Represents a single to-do item managed by the user.

| Field | Type | Constraints | Default |
|-------|------|-------------|---------|
| id | int | Unique, auto-generated, sequential starting from 1, never reused after deletion | (assigned by TaskStore) |
| title | str | Non-empty, not whitespace-only (stripped length > 0) | (required) |
| description | str | Can be empty | "" |
| status | TaskStatus | One of: INCOMPLETE, COMPLETE | INCOMPLETE |

### TaskStatus (Enum)

Represents the completion state of a task.

| Value | Display | Description |
|-------|---------|-------------|
| INCOMPLETE | `[ ]` | Task has not been completed |
| COMPLETE | `[X]` | Task has been completed |

## State Transitions

```
Task lifecycle:
  Created → INCOMPLETE (default on creation)
  INCOMPLETE → COMPLETE (toggle)
  COMPLETE → INCOMPLETE (toggle)
  Any state → Deleted (permanent removal)
```

## Validation Rules

- **Title**: Must not be empty after stripping whitespace. `title.strip()` must have length > 0.
- **Description**: No validation required. Empty string is valid.
- **ID**: Managed internally by TaskStore. Users cannot set or change IDs.
- **Status**: Can only be changed via toggle operation (not set directly by user).

## ID Generation Strategy

- IDs are sequential integers starting from 1.
- A private counter `_next_id` in TaskStore tracks the next available ID.
- Counter increments on every add, regardless of deletions.
- Deleted IDs are never reused (FR-008).
- Example: Add (ID=1), Add (ID=2), Delete ID=1, Add (ID=3) — not ID=1.

## Service Layer: TaskStore

The TaskStore class manages a collection of Task objects in memory.

| Operation | Input | Output | Error Conditions |
|-----------|-------|--------|-----------------|
| add | title: str, description: str | Task (newly created) | Title empty or whitespace-only |
| get | id: int | Task or None | None if ID not found |
| list_all | (none) | list[Task] | (empty list if no tasks) |
| update | id: int, title: str or None, description: str or None | Task (updated) | ID not found; new title empty/whitespace-only |
| delete | id: int | Task (deleted) | ID not found |
| toggle | id: int | Task (toggled) | ID not found |

## Evolution Notes (Phase II)

This data model is designed for easy migration to SQLModel in Phase II:
- `dataclass` fields map directly to SQLModel columns.
- `TaskStatus` enum maps to a database string/enum column.
- `TaskStore` methods map to CRUD repository/service methods.
- New fields (priority, tags, due_date) will be added as optional fields with defaults.
