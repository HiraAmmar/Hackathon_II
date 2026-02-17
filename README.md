# Evolution of Todo

A to-do app evolving from a Python console application to a cloud-native AI chatbot on Kubernetes.

**Current Phase**: Phase I — In-Memory Python Console App

## Features

- Add tasks with a title and optional description
- View all tasks in a formatted list with status indicators
- Toggle task completion status (complete/incomplete)
- Update task title or description
- Delete tasks by ID
- Input validation and error handling

## Prerequisites

- Python 3.13+
- [UV](https://docs.astral.sh/uv/) package manager

## Setup

```bash
# Install dependencies
uv sync
```

## Run the Application

```bash
uv run python -m src.cli
```

## Run Tests

```bash
uv run pytest
```

## Run Linter

```bash
uv run ruff check src/ tests/
```

## Project Structure

```
src/
├── models/task.py          # Task dataclass and TaskStatus enum
├── services/task_store.py  # In-memory task storage service
└── cli/main.py             # Console interface with menu loop

tests/
├── test_task_model.py      # Unit tests for Task model
└── test_task_store.py      # Unit tests for TaskStore service
```
