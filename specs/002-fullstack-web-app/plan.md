# Implementation Plan: Full-Stack Web Application

**Branch**: `002-fullstack-web-app` | **Date**: 2026-02-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/002-fullstack-web-app/spec.md`

## Summary

Transform the Phase I in-memory console todo app into a full-stack web application. The backend is a Python FastAPI REST API using SQLModel ORM connected to a Neon Serverless PostgreSQL database. The frontend is a Next.js (React) web application with Tailwind CSS. The Task domain model evolves from a Python dataclass to a SQLModel table with new fields: priority, tags, due_date, created_at, updated_at. All 5 Phase I operations (add, view, toggle, update, delete) are preserved. New capabilities include search, filter, sort, and visual priority/tag indicators.

## Technical Context

**Language/Version**: Python 3.13+ (backend), TypeScript/JavaScript (frontend via Next.js)
**Primary Dependencies**: FastAPI (web framework), SQLModel (ORM combining SQLAlchemy + Pydantic), uvicorn (ASGI server), psycopg2-binary (PostgreSQL driver), Next.js 14+ (React framework), Tailwind CSS (styling)
**Storage**: Neon Serverless PostgreSQL (free tier, connection string via .env)
**Testing**: pytest (backend API + model tests), manual browser testing (frontend)
**Target Platform**: Local development (backend: localhost:8000, frontend: localhost:3000)
**Project Type**: Web application (separate backend/ and frontend/ directories)
**Performance Goals**: Single-user app — no concurrent load requirements
**Constraints**: Free Neon tier limits, single-user (no auth), local development only
**Scale/Scope**: Single user, ~100 tasks max, learning project

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Clean Domain Model | PASS | Task entity remains the single source of truth. SQLModel model in backend/src/models/task.py. Frontend consumes via API — no business logic in UI. |
| II. Spec-Driven Development | PASS | Full SDD workflow followed: specify → clarify → plan → tasks → implement. Spec has 27 FRs, 31 acceptance scenarios. |
| III. Test-First Validation | PASS | Backend will have pytest tests for model validation, service operations, and API endpoints. Tests runnable via `uv run pytest`. |
| IV. Incremental Evolution | PASS | Phase I src/ remains untouched and deprecated. New backend/ and frontend/ directories added. Task model grows additively — new fields (priority, tags, due_date, created_at, updated_at) all have defaults. |
| V. Simplicity and Clarity | PASS | FastAPI + SQLModel is the simplest Python web framework combo. Next.js with App Router is beginner-friendly. Tailwind avoids CSS file complexity. No unnecessary abstractions. |
| VI. Reproducible Environment | PASS | Backend uses UV with pyproject.toml. Frontend uses npm with package.json. .env for database credentials. README updated with Phase II run instructions. |

## Project Structure

### Documentation (this feature)

```text
specs/002-fullstack-web-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (API contracts)
│   └── api-endpoints.md
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py           # SQLModel Task model (evolved from Phase I dataclass)
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py   # Database-backed CRUD + search/filter/sort
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── tasks.py      # FastAPI route handlers
│   └── db/
│       ├── __init__.py
│       └── connection.py     # Neon DB engine + session setup
├── tests/
│   ├── __init__.py
│   ├── test_task_model.py    # Task model validation tests
│   └── test_task_service.py  # Service layer tests
├── main.py                   # FastAPI app entry point
├── pyproject.toml            # Backend Python dependencies
└── .env                      # DATABASE_URL (not committed)

frontend/
├── src/
│   └── app/
│       ├── layout.tsx        # Root layout with metadata
│       ├── page.tsx          # Main todo page
│       └── components/
│           ├── TaskList.tsx   # Task list display with completion styling
│           ├── TaskForm.tsx   # Add/edit task form (title, desc, priority, tags, due date)
│           └── FilterBar.tsx  # Search box, filter dropdowns, sort selector
├── package.json              # Frontend dependencies
├── next.config.js            # Next.js configuration
├── tailwind.config.js        # Tailwind CSS configuration
└── tsconfig.json             # TypeScript configuration

src/                          # Phase I CLI (preserved, deprecated)
```

**Structure Decision**: Web application layout with separate `backend/` and `frontend/` directories. Phase I `src/` stays at root untouched per constitution principle IV (Incremental Evolution). Backend has its own `pyproject.toml` managed by UV. Frontend has its own `package.json` managed by npm.

## Complexity Tracking

No constitution violations. No complexity justifications needed.
