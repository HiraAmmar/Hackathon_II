# Research: Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

## Research Topics

### 1. Python Data Model Approach

**Decision**: Use `dataclasses.dataclass` for the Task entity with `enum.Enum` for status.

**Rationale**: Dataclasses are built into Python's standard library (no external dependency), provide automatic `__init__`, `__repr__`, and `__eq__` methods, support type hints natively, and are the simplest way to define structured data in Python 3.13. They can be easily converted to SQLModel/Pydantic models in Phase II since both libraries support similar field definitions.

**Alternatives considered**:
- **Pydantic BaseModel**: More powerful validation, but adds an external dependency. Overkill for Phase I where validation is simple (non-empty title). Better suited for Phase II with API request/response validation.
- **Named tuples**: Immutable, which makes updating fields awkward. Would require creating new instances for every change.
- **Plain dictionaries**: No type safety, no IDE autocompletion, harder to maintain. Against constitution principle V (Simplicity and Clarity with type hints).

### 2. In-Memory Storage Pattern

**Decision**: Use a Python `list[Task]` inside a `TaskStore` class with a private `_next_id` counter.

**Rationale**: A list is the simplest collection for ordered, mutable data. The TaskStore class encapsulates all storage operations (add, get, list, update, delete, toggle) and manages ID generation. This service-layer pattern cleanly separates storage logic from the CLI, following constitution principle I (Clean Domain Model).

**Alternatives considered**:
- **Dictionary (`dict[int, Task]`)**: O(1) lookup by ID, but adds complexity. For <100 tasks, list iteration is fast enough and preserves insertion order naturally.
- **Global list variable**: No encapsulation, harder to test, violates separation of concerns.
- **SQLite in-memory**: Adds SQL complexity without benefit for Phase I. Better suited for Phase II with real persistence.

### 3. CLI Interaction Pattern

**Decision**: Use Python's built-in `input()` function with a while-loop menu pattern.

**Rationale**: `input()` is the standard way to read user input in Python console apps. A while-loop with a numbered menu is the most common and beginner-friendly pattern for console applications. No external libraries needed.

**Alternatives considered**:
- **Click library**: Full CLI framework with argument parsing. Overkill for an interactive menu-driven app. Better suited for command-line tools with flags/arguments.
- **Rich library**: Beautiful terminal formatting. Adds external dependency. Nice-to-have but against constitution principle V (start simple).
- **argparse**: Standard library, but designed for command-line arguments, not interactive menus.

### 4. Testing Strategy

**Decision**: Use pytest with unit tests for model and service layers. No tests for CLI layer in Phase I.

**Rationale**: The model and service layers contain all business logic and are easy to test without mocking `input()`. The CLI layer is thin (just display and input) and testing it requires mocking stdin/stdout, which adds complexity without proportional value for Phase I. All 5 user stories can be validated through service-layer tests.

**Alternatives considered**:
- **unittest (standard library)**: More verbose than pytest. pytest is the de facto Python testing standard and runs unittest-style tests too.
- **Full CLI testing with capsys/monkeypatch**: Possible with pytest but adds complexity. Deferred to later phases if needed.

### 5. Project Setup with UV

**Decision**: Use UV for project initialization, dependency management, and script running.

**Rationale**: UV is a fast, modern Python package manager that replaces pip + venv. It creates a `pyproject.toml` file (PEP 621 standard), manages virtual environments automatically, and provides `uv run` to execute scripts in the correct environment. This aligns with constitution principle VI (Reproducible Environment).

**Alternatives considered**:
- **pip + venv**: Traditional approach but requires manual virtual environment management. Slower dependency resolution.
- **Poetry**: Feature-rich but slower than UV and uses a non-standard `pyproject.toml` format for dependencies.
- **Conda**: Designed for data science environments. Overkill for a simple Python project.
