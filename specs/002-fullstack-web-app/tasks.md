# Tasks: Full-Stack Web Application

**Input**: Design documents from `specs/002-fullstack-web-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/api-endpoints.md, research.md, quickstart.md

**Tests**: Included — constitution principle III (Test-First Validation) requires acceptance tests.

**Organization**: Tasks grouped by user story for independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Backend**: `backend/src/`, `backend/tests/`
- **Frontend**: `frontend/src/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create project directories, dependency files, and configuration for both backend and frontend.

- [x] T001 Create backend project directory structure: backend/src/models/, backend/src/services/, backend/src/api/routes/, backend/src/db/, backend/tests/
- [x] T002 Create backend/pyproject.toml with dependencies: fastapi, uvicorn, sqlmodel, psycopg2-binary, python-dotenv, pytest, ruff, httpx (test client)
- [x] T003 [P] Create backend/.env with DATABASE_URL placeholder and backend/.env.example for reference
- [x] T004 [P] Create backend/.gitignore to exclude .env, __pycache__, .pytest_cache
- [x] T005 Initialize frontend with Next.js: run `npx create-next-app@latest frontend` with TypeScript, Tailwind CSS, App Router, src/ directory
- [x] T006 [P] Update root .gitignore to include frontend/node_modules/, frontend/.next/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Database connection and Task model — MUST complete before any user story.

**CRITICAL**: No user story work can begin until this phase is complete.

- [x] T007 Create database connection module in backend/src/db/connection.py — load DATABASE_URL from .env, create SQLModel engine with Neon connection string, create get_session dependency
- [x] T008 Create Task SQLModel in backend/src/models/task.py — all 9 fields (id, title, description, status, priority, tags, due_date, created_at, updated_at) with Column types matching data-model.md PostgreSQL schema
- [x] T009 Create backend/src/models/__init__.py exporting Task model
- [x] T010 [P] Create all __init__.py files: backend/src/__init__.py, backend/src/services/__init__.py, backend/src/api/__init__.py, backend/src/api/routes/__init__.py, backend/src/db/__init__.py, backend/tests/__init__.py
- [x] T011 Create backend/main.py — FastAPI app instance, include CORS middleware (allow localhost:3000), include task routes, add startup event to create database tables via SQLModel.metadata.create_all
- [x] T012 Create test for Task model validation in backend/tests/test_task_model.py — test default values, required title, status enum, priority enum, tag validation

**Checkpoint**: Database connected, Task model defined, FastAPI app skeleton running. Run `uv sync` and `uv run python -c "from src.models.task import Task; print('OK')"` to verify.

---

## Phase 3: User Story 1 — Backend API with Database Persistence (Priority: P1) MVP

**Goal**: Full REST API with 6 endpoints (list, get, create, update, delete, toggle) backed by Neon PostgreSQL. Data persists across restarts.

**Independent Test**: Send HTTP requests to all endpoints via FastAPI's /docs page or curl. Stop and restart server — tasks remain.

### Tests for User Story 1

- [x] T013 [P] [US1] Write API tests for create + get + list endpoints in backend/tests/test_api_tasks.py — use httpx TestClient, test POST creates task with defaults, GET returns task, GET list returns all tasks
- [x] T014 [P] [US1] Write API tests for update + delete + toggle endpoints in backend/tests/test_api_tasks.py — test PATCH updates fields, DELETE removes task, PATCH toggle flips status
- [x] T015 [P] [US1] Write API tests for error cases in backend/tests/test_api_tasks.py — test 404 for missing task, 422 for empty title, 422 for invalid priority

### Implementation for User Story 1

- [x] T016 [US1] Create TaskService in backend/src/services/task_service.py — CRUD functions: create_task, get_task, list_tasks, update_task, delete_task, toggle_task, all using SQLModel Session
- [x] T017 [US1] Create API route handlers in backend/src/api/routes/tasks.py — 6 endpoints per contracts/api-endpoints.md: GET /api/tasks, GET /api/tasks/{id}, POST /api/tasks, PATCH /api/tasks/{id}, DELETE /api/tasks/{id}, PATCH /api/tasks/{id}/toggle
- [x] T018 [US1] Add request/response Pydantic models in backend/src/api/routes/tasks.py — TaskCreate (title required, optional desc/priority/tags/due_date), TaskUpdate (all optional), TaskResponse
- [x] T019 [US1] Add input validation in backend/src/api/routes/tasks.py — reject empty/whitespace titles, validate priority enum, validate tag length (max 50 chars), strip whitespace from tags
- [x] T020 [US1] Run backend tests: `cd backend && uv run pytest -v` — all tests must pass

**Checkpoint**: All 6 API endpoints work. Test via http://localhost:8000/docs. Stop server, restart, tasks still present. All pytest tests pass.

---

## Phase 4: User Story 2 — Frontend Task List and CRUD Operations (Priority: P2)

**Goal**: Next.js web page showing tasks with add, edit, toggle, and delete. Calls backend API. Completed tasks show strikethrough + grey.

**Independent Test**: Open http://localhost:3000, add a task, see it in list, edit it, toggle it, delete it. Refresh page — changes persist.

### Implementation for User Story 2

- [x] T021 [US2] Create API helper functions in frontend/src/app/lib/api.ts — fetchTasks, fetchTask, createTask, updateTask, deleteTask, toggleTask functions using fetch() to call backend at localhost:8000
- [x] T022 [US2] Create TaskList component in frontend/src/app/components/TaskList.tsx — display tasks in a list, show title/description, checkbox for toggle, edit/delete buttons, strikethrough + muted grey for completed tasks
- [x] T023 [US2] Create TaskForm component in frontend/src/app/components/TaskForm.tsx — form with title (required) and description fields, add button, also supports edit mode (pre-filled fields, save button)
- [x] T024 [US2] Build main page in frontend/src/app/page.tsx — "use client" directive, fetch and display tasks on load (sorted by created_at desc), integrate TaskForm (add mode), integrate TaskList with toggle/edit/delete handlers
- [x] T025 [US2] Add error handling in frontend/src/app/page.tsx — show loading indicator during API calls, display user-friendly error message if backend unreachable, show "No tasks yet" when list is empty
- [x] T026 [US2] Update frontend/src/app/layout.tsx — set page title "Evolution of Todo", add basic Tailwind styling for app container

**Checkpoint**: Full CRUD works in browser. Add, view, edit, toggle (with strikethrough), delete all functional. Refresh preserves changes. Error message shows if backend is stopped.

---

## Phase 5: User Story 3 — Priorities, Tags, and Due Dates (Priority: P3)

**Goal**: Add priority selector, tag input, and date picker to the form. Display priority colors, tag badges, and overdue indicators in the task list.

**Independent Test**: Create tasks with different priorities/tags/due dates. Verify color indicators, badge display, and overdue warning for past dates.

### Implementation for User Story 3

- [x] T027 [US3] Extend TaskForm in frontend/src/app/components/TaskForm.tsx — add priority dropdown (high/medium/low, default medium), comma-separated tag input field, date picker for due date
- [x] T028 [US3] Extend TaskList in frontend/src/app/components/TaskList.tsx — add priority color indicators (red=high, amber=medium, green=low), tag badges as colored pills, due date display in human-readable format, overdue warning (red text/icon) for past due + incomplete tasks
- [x] T029 [US3] Update main page in frontend/src/app/page.tsx — pass priority/tags/due_date through create and edit flows, handle tag string-to-array conversion (split by comma, trim whitespace, filter empty)

**Checkpoint**: Priority colors visible, tag badges render, due dates display. Overdue tasks show warning. Default priority is "medium", no badges for empty tags, "No due date" for null.

---

## Phase 6: User Story 4 — Search, Filter, and Sort (Priority: P4)

**Goal**: Search box, filter dropdowns (status, priority, tag), and sort selector. Backend query params handle all filtering/sorting.

**Independent Test**: Create 10+ tasks with varying titles/priorities/tags/statuses. Search by keyword, filter by priority, filter by tag, sort by due date/priority/title. Combine filters. Clear all filters.

### Tests for User Story 4

- [x] T030 [P] [US4] Write backend tests for search/filter/sort in backend/tests/test_api_tasks.py — test search by keyword, filter by status, filter by priority, filter by tag, sort by due_date/priority/title, combined filters, default sort order

### Implementation for User Story 4

- [x] T031 [US4] Add search/filter/sort query params to list_tasks in backend/src/services/task_service.py — search (ILIKE on title+description), filter by status/priority/tag (WHERE clauses), sort_by + sort_order params, default sort: created_at desc
- [x] T032 [US4] Update GET /api/tasks route in backend/src/api/routes/tasks.py — accept query params (search, status, priority, tag, sort_by, sort_order), pass to service, validate sort_by/sort_order values
- [x] T033 [US4] Create FilterBar component in frontend/src/app/components/FilterBar.tsx — search text input, status dropdown (all/incomplete/complete), priority dropdown (all/high/medium/low), tag dropdown (dynamically populated from unique tags across tasks), sort dropdown (created date/due date/priority/title)
- [x] T034 [US4] Integrate FilterBar into main page in frontend/src/app/page.tsx — pass filter/sort state to API calls, re-fetch tasks when any filter changes, add "Clear all filters" button
- [x] T035 [US4] Run all backend tests: `cd backend && uv run pytest -v` — all tests including search/filter/sort must pass

**Checkpoint**: Search narrows results, filters work individually and combined (AND logic), sort reorders correctly. Tag dropdown shows only tags from existing tasks. Clear filters restores full list.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation, documentation, and cleanup.

- [x] T036 [P] Update root README.md with Phase II instructions — how to start backend and frontend, link to quickstart.md
- [x] T037 Run full test suite: `cd backend && uv run pytest -v` — all tests must pass
- [x] T038 Run quickstart.md validation — follow quickstart steps from scratch, verify both servers start, CRUD works end-to-end
- [x] T039 [P] Run ruff linter on backend: `cd backend && uv run ruff check src/ tests/` — fix any issues

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 completion — BLOCKS all user stories
- **US1 (Phase 3)**: Depends on Phase 2 — backend API must work before frontend
- **US2 (Phase 4)**: Depends on Phase 3 — frontend needs working API endpoints
- **US3 (Phase 5)**: Depends on Phase 4 — extends existing form and list components
- **US4 (Phase 6)**: Depends on Phase 3 (backend) + Phase 5 (frontend with priority/tags) — adds search/filter/sort
- **Polish (Phase 7)**: Depends on all user stories complete

### User Story Dependencies

```
Phase 1 (Setup) → Phase 2 (Foundation) → Phase 3 (US1: API)
                                              ↓
                                         Phase 4 (US2: Frontend CRUD)
                                              ↓
                                         Phase 5 (US3: Priority/Tags/Dates)
                                              ↓
                                         Phase 6 (US4: Search/Filter/Sort)
                                              ↓
                                         Phase 7 (Polish)
```

Note: For this project, user stories are sequential because each builds on the previous (frontend needs API, priority/tags extend form, search/filter needs priority/tags). This is by design — a learning project where each story teaches a new concept.

### Within Each Phase

- Tests (if included) written first
- Models/data before services
- Services before routes/API
- Backend before frontend (for same feature)
- Core implementation before error handling

### Parallel Opportunities

- T003 + T004: Both config files, no dependencies
- T005 + T006: Frontend init parallel with gitignore update
- T010: All __init__.py files in parallel
- T013 + T014 + T015: All test files can be written in parallel
- T036 + T039: README and linting in parallel

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T006)
2. Complete Phase 2: Foundation (T007-T012)
3. Complete Phase 3: US1 Backend API (T013-T020)
4. **STOP and VALIDATE**: Test all 6 endpoints via /docs, verify persistence
5. This alone is a working product (API-only todo app)

### Incremental Delivery

1. Setup + Foundation → Project skeleton ready
2. US1 (Backend API) → API works, data persists → **MVP!**
3. US2 (Frontend CRUD) → Browser-based CRUD → Usable web app
4. US3 (Priorities/Tags) → Visual organization → Feature-rich app
5. US4 (Search/Filter/Sort) → Power user features → Complete app
6. Polish → Clean, tested, documented → Ship-ready

---

## Summary

| Metric | Count |
|--------|-------|
| Total tasks | 39 |
| Phase 1 (Setup) | 6 |
| Phase 2 (Foundation) | 6 |
| Phase 3 (US1: Backend API) | 8 |
| Phase 4 (US2: Frontend CRUD) | 6 |
| Phase 5 (US3: Priority/Tags) | 3 |
| Phase 6 (US4: Search/Filter/Sort) | 6 |
| Phase 7 (Polish) | 4 |
| Parallel opportunities | 10 task groups |
| Suggested MVP | Phase 1 + 2 + 3 (US1 only, 20 tasks) |
