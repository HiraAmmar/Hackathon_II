# Tasks: Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md, research.md, quickstart.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python project with UV: run `uv init`, configure pyproject.toml with project name "evolution-of-todo", version "0.1.0", requires-python ">=3.13"
- [x] T002 Add dev dependencies: run `uv add --dev pytest ruff`
- [x] T003 [P] Create source directory structure: src/__init__.py, src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py
- [x] T004 [P] Create test directory structure: tests/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core domain model and storage service that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create TaskStatus enum and Task dataclass in src/models/task.py with fields: id (int), title (str), description (str, default ""), status (TaskStatus, default INCOMPLETE). Include type hints and docstrings.
- [x] T006 Create TaskStore class in src/services/task_store.py with: private _tasks list, private _next_id counter starting at 1, and methods: add(title, description) -> Task, get(id) -> Task|None, list_all() -> list[Task], update(id, title, description) -> Task, delete(id) -> Task, toggle(id) -> Task. Title validation must strip whitespace and reject empty. Raise ValueError for not-found IDs.
- [x] T007 [P] Create unit tests for Task model in tests/test_task_model.py: test default values, test status enum values, test task creation with all fields
- [x] T008 Create unit tests for TaskStore in tests/test_task_store.py: test add (returns Task with correct ID), test sequential IDs, test get by ID (found and not found), test list_all (empty and with tasks), test update (title only, description only, both, not found, empty title rejected), test delete (success and not found, IDs not reused), test toggle (incomplete->complete, complete->incomplete, not found), test whitespace-only title rejected

**Checkpoint**: Foundation ready — run `uv run pytest` to verify all tests pass before proceeding

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1)

**Goal**: User can add tasks with a title and optional description via the console menu

**Independent Test**: Run the app, select "Add Task", enter title and description, verify confirmation with assigned ID

### Implementation for User Story 1

- [x] T009 [US1] Create the main menu display function in src/cli/main.py that prints the menu header and 6 numbered options (Add Task, View All Tasks, Toggle Task Status, Update Task, Delete Task, Exit) per contracts/cli-interface.md
- [x] T010 [US1] Implement the add_task handler function in src/cli/main.py that prompts for title and description, validates title (non-empty, not whitespace-only), calls TaskStore.add(), and displays success message with ID
- [x] T011 [US1] Implement the main loop in src/cli/main.py with a while True loop that shows the menu, reads user choice, and dispatches to the add_task handler for option "1". Handle invalid menu choices with "Invalid option. Please choose 1-6." Handle KeyboardInterrupt with "Goodbye!" message.
- [x] T012 [US1] Create src/cli/__main__.py (2 lines) that imports and calls the main loop, enabling `python -m src.cli` entry point

**Checkpoint**: Run `uv run python -m src.cli`, select "1", add a task — verify it shows "Task added successfully! (ID: 1)"

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: User can see all tasks in a formatted table with ID, status checkbox, and title

**Independent Test**: Add a few tasks, select "View All Tasks", verify formatted list appears with correct columns

### Implementation for User Story 2

- [x] T013 [US2] Implement the view_tasks handler function in src/cli/main.py that calls TaskStore.list_all(), displays formatted table (ID | Status | Title) with [ ] or [X] indicators, or "No tasks yet. Add one!" if empty. Wire to menu option "2" in the main loop.

**Checkpoint**: Run app, add 2 tasks, select "2" to view — verify formatted table with IDs, status indicators, and titles

---

## Phase 5: User Story 3 - Toggle Task Status (Priority: P3)

**Goal**: User can mark a task as complete or incomplete by entering its ID

**Independent Test**: Add a task, toggle its status, view tasks to confirm the checkbox changed

### Implementation for User Story 3

- [x] T014 [US3] Implement the toggle_task handler function in src/cli/main.py that prompts for task ID, validates numeric input, calls TaskStore.toggle(), and displays "Task '{title}' marked as COMPLETE/INCOMPLETE." Handle not-found and non-numeric errors. Wire to menu option "3" in the main loop.

**Checkpoint**: Run app, add a task, toggle it via option "3", view tasks via option "2" — verify status changed from [ ] to [X]

---

## Phase 6: User Story 4 - Update Task Details (Priority: P4)

**Goal**: User can update a task's title or description, keeping unchanged fields by pressing Enter

**Independent Test**: Add a task, update its title, view tasks to confirm the change

### Implementation for User Story 4

- [x] T015 [US4] Implement the update_task handler function in src/cli/main.py that prompts for task ID, shows current title and description, prompts for new values (Enter to keep current), validates new title if provided (non-empty, not whitespace-only), calls TaskStore.update(), and displays "Task updated successfully!" Handle not-found and non-numeric errors. Wire to menu option "4" in the main loop.

**Checkpoint**: Run app, add a task, update its title via option "4", view via option "2" — verify title changed

---

## Phase 7: User Story 5 - Delete a Task (Priority: P5)

**Goal**: User can delete a task by ID and it no longer appears in the list

**Independent Test**: Add a task, delete it, view tasks to confirm it's gone

### Implementation for User Story 5

- [x] T016 [US5] Implement the delete_task handler function in src/cli/main.py that prompts for task ID, validates numeric input, calls TaskStore.delete(), and displays "Task '{title}' deleted." Handle not-found and non-numeric errors. Wire to menu option "5" in the main loop.
- [x] T017 [US5] Wire the Exit option ("6") in the main loop to print "Goodbye!" and break the loop

**Checkpoint**: Run app, add 2 tasks, delete one via option "5", view via option "2" — verify only 1 remains. Add another — verify it gets ID 3 (not reusing deleted ID).

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final validation, documentation, and cleanup

- [x] T018 [P] Configure ruff in pyproject.toml: target-version = "py313", line-length = 100, select = ["E", "F", "I"]. Run `uv run ruff check src/ tests/` and fix any issues.
- [x] T019 [P] Create README.md at project root with: project title, description, prerequisites (Python 3.13+, UV), setup instructions (uv sync), run command (uv run python -m src.cli), test command (uv run pytest), lint command (uv run ruff check), and a brief feature list.
- [x] T020 Run full validation: `uv run pytest` (all tests pass), `uv run ruff check src/ tests/` (no lint errors), manually test all 6 menu options including error cases (empty title, invalid ID, non-numeric input, Ctrl+C).

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Setup completion — BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational — creates CLI framework all other stories plug into
- **User Stories 2-5 (Phases 4-7)**: Depend on User Story 1 (need the menu loop and CLI structure)
  - US2, US3, US4, US5 are independent of each other once US1 is complete
- **Polish (Phase 8)**: Depends on all user stories being complete

### Within Each User Story

- Models and services are in Foundational (shared by all stories)
- CLI handlers wire into the existing main loop from US1
- Each story adds one handler function and wires it to the menu

### Parallel Opportunities

- T003 and T004 (directory creation) can run in parallel
- T007 and T008 (tests) can run after T005 and T006 respectively, T007 is parallel with T006
- T018 and T019 (ruff config and README) can run in parallel
- US2, US3, US4, US5 handlers can conceptually run in parallel (different functions, same file but independent sections)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T008)
3. Complete Phase 3: User Story 1 (T009-T012)
4. **STOP and VALIDATE**: Run app, add a task — it works!
5. This alone is a deployable MVP

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US1 (Add Task + Menu) → Test independently → MVP!
3. Add US2 (View Tasks) → Now you can see what you added
4. Add US3 (Toggle Status) → Core workflow complete (add, view, toggle)
5. Add US4 (Update Task) → Edit capability
6. Add US5 (Delete Task + Exit) → Full CRUD
7. Polish → README, linting, final validation
