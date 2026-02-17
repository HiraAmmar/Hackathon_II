# Quickstart: Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

## Prerequisites

- Python 3.13+ installed
- UV package manager installed

## Setup

```bash
# Clone the repository (if not already done)
cd Hackathon_II

# Install dependencies
uv sync

# Verify installation
uv run python --version
```

## Run the Application

```bash
uv run python -m src.cli
```

This launches the interactive menu. Use numbers 1-6 to navigate.

## Run Tests

```bash
uv run pytest
```

## Run Linter

```bash
uv run ruff check src/ tests/
```

## Example Session

```text
=============================
     TODO APP - Main Menu
=============================
1. Add Task
2. View All Tasks
3. Toggle Task Status
4. Update Task
5. Delete Task
6. Exit
=============================
Choose an option (1-6): 1

--- Add New Task ---
Title: Buy groceries
Description (press Enter to skip): Milk, eggs, bread

Task added successfully! (ID: 1)

Choose an option (1-6): 1

--- Add New Task ---
Title: Call dentist
Description (press Enter to skip):

Task added successfully! (ID: 2)

Choose an option (1-6): 2

--- Your Tasks ---
ID  | Status | Title
----|--------|------------------
1   | [ ]    | Buy groceries
2   | [ ]    | Call dentist

Choose an option (1-6): 3

--- Toggle Task Status ---
Enter task ID: 1

Task 'Buy groceries' marked as COMPLETE.

Choose an option (1-6): 2

--- Your Tasks ---
ID  | Status | Title
----|--------|------------------
1   | [X]    | Buy groceries
2   | [ ]    | Call dentist

Choose an option (1-6): 6
Goodbye!
```
