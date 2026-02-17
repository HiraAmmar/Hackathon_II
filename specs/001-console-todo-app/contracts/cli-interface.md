# CLI Interface Contract: Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

Since this is a console application (not a REST API), this document defines the CLI interface contract — the exact menu structure, prompts, and output formats the user will interact with.

## Main Menu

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
Choose an option (1-6):
```

## Operation Contracts

### 1. Add Task

**Prompts**:
```text
--- Add New Task ---
Title:
Description (press Enter to skip):
```

**Success output**:
```text
Task added successfully! (ID: {id})
```

**Error output** (empty/whitespace title):
```text
Title cannot be empty.
```

### 2. View All Tasks

**Success output** (tasks exist):
```text
--- Your Tasks ---
ID  | Status | Title
----|--------|------------------
1   | [ ]    | Buy groceries
2   | [X]    | Call dentist
```

**Empty output** (no tasks):
```text
No tasks yet. Add one!
```

### 3. Toggle Task Status

**Prompt**:
```text
--- Toggle Task Status ---
Enter task ID:
```

**Success output** (incomplete → complete):
```text
Task 'Buy groceries' marked as COMPLETE.
```

**Success output** (complete → incomplete):
```text
Task 'Buy groceries' marked as INCOMPLETE.
```

**Error output** (not found):
```text
Task with ID {id} not found.
```

**Error output** (non-numeric):
```text
Invalid input. Please enter a number.
```

### 4. Update Task

**Prompt**:
```text
--- Update Task ---
Enter task ID:
```

**After valid ID**:
```text
Current title: Buy groceries
New title (press Enter to keep current):
Current description: Milk, eggs
New description (press Enter to keep current):
```

**Success output**:
```text
Task updated successfully!
```

**Error output** (not found):
```text
Task with ID {id} not found.
```

**Error output** (whitespace-only title):
```text
Title cannot be empty.
```

### 5. Delete Task

**Prompt**:
```text
--- Delete Task ---
Enter task ID:
```

**Success output**:
```text
Task 'Buy groceries' deleted.
```

**Error output** (not found):
```text
Task with ID {id} not found.
```

### 6. Exit

**Output**:
```text
Goodbye!
```

### Invalid Menu Option

**Error output**:
```text
Invalid option. Please choose 1-6.
```

### Ctrl+C (KeyboardInterrupt)

**Output**:
```text

Goodbye!
```
