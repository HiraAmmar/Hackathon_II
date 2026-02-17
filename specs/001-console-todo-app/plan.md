# Implementation Plan: Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a Python console to-do application with in-memory storage. The app provides a text-based menu for 5 CRUD operations (add, view, toggle status, update, delete) on Task entities. Uses Python dataclasses for the domain model, a list-based in-memory store with a service layer, and a CLI module for user interaction via `input()`.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only for production code)
**Storage**: In-memory Python list (no persistence)
**Testing**: pytest 8.0+
**Target Platform**: Cross-platform terminal (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: Instant response for all operations (in-memory, single user)
**Constraints**: No external dependencies for production code; dev dependencies only for testing and linting
**Scale/Scope**: Single user, single session, ~100 tasks maximum (no practical limit enforced)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Clean Domain Model | PASS | Task dataclass in models/, TaskStore service in services/, CLI in cli/ — clear separation |
| II. Spec-Driven Development | PASS | Spec complete with 12 FRs, 5 user stories, clarifications resolved |
| III. Test-First Validation | PASS | pytest configured; tests/ directory planned for model and service tests |
| IV. Incremental Evolution | PASS | Domain model uses dataclass — easily convertible to SQLModel in Phase II |
| V. Simplicity and Clarity | PASS | Standard library only; dataclass for model; list for storage; type hints throughout |
| VI. Reproducible Environment | PASS | UV for package management; pyproject.toml for config; README.md planned |

All gates pass. No violations to justify.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contract)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass + TaskStatus enum
├── services/
│   ├── __init__.py
│   └── task_store.py    # In-memory TaskStore (add, get, list, update, delete, toggle)
└── cli/
    ├── __init__.py
    └── main.py          # Menu loop, user input handling, display formatting

tests/
├── __init__.py
├── test_task_model.py   # Unit tests for Task creation, defaults, validation
└── test_task_store.py   # Unit tests for all TaskStore operations
```

**Structure Decision**: Single project layout selected. This is a console application with no frontend/backend split. The `src/` directory uses three sub-packages: `models/` for the domain model, `services/` for business logic, and `cli/` for the user interface. This mirrors the Clean Domain Model principle and prepares for Phase II where `models/` and `services/` will be reused by the FastAPI backend.

## Complexity Tracking

No violations. All choices align with constitution principles.
