# Feature Specification: Console Todo App

**Feature Branch**: `001-console-todo-app`
**Created**: 2026-02-09
**Status**: Draft
**Input**: User description: "A Python console to-do application that stores tasks in memory. The user interacts via a numbered text menu in the terminal. Tasks have a title, description, completion status, and an auto-generated sequential integer ID."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task by providing a title and description so that I can track things I need to do. When I select the "Add Task" option from the menu, the app prompts me for a title (required) and a description (optional). After entering the details, the app confirms the task was added and shows the assigned ID.

**Why this priority**: Adding tasks is the most fundamental operation. Without it, no other feature has anything to work with. This is the absolute MVP.

**Independent Test**: Can be fully tested by running the app, selecting "Add Task", entering a title and description, and verifying the confirmation message with the assigned ID.

**Acceptance Scenarios**:

1. **Given** the app is running and showing the main menu, **When** the user selects "Add Task" and enters title "Buy groceries" and description "Milk, eggs, bread", **Then** the app displays "Task added successfully! (ID: 1)" and returns to the main menu.
2. **Given** the app is running, **When** the user selects "Add Task" and enters title "Call dentist" with no description, **Then** the app creates the task with an empty description and confirms with the assigned ID.
3. **Given** the app is running, **When** the user selects "Add Task" and enters an empty title, **Then** the app displays an error message "Title cannot be empty" and prompts the user to try again.

---

### User Story 2 - View All Tasks (Priority: P2)

As a user, I want to see all my tasks in a formatted list so that I can review what I need to do. The list shows each task's ID, completion status as a checkbox indicator, and title. If there are no tasks, a friendly message is shown instead.

**Why this priority**: Viewing tasks is essential to verify that adding works and to see what needs to be done. It is the natural complement to adding.

**Independent Test**: Can be tested by adding a few tasks first, then selecting "View All Tasks" to verify the formatted list displays correctly with IDs, status indicators, and titles.

**Acceptance Scenarios**:

1. **Given** two tasks exist (ID 1: "Buy groceries" incomplete, ID 2: "Call dentist" complete), **When** the user selects "View All Tasks", **Then** the app displays a formatted table with columns for ID, Status ([ ] or [X]), and Title showing both tasks.
2. **Given** no tasks exist, **When** the user selects "View All Tasks", **Then** the app displays "No tasks yet. Add one!"

---

### User Story 3 - Mark Task Complete or Incomplete (Priority: P3)

As a user, I want to toggle a task's completion status so that I can track my progress. When I select this option, the app asks for the task ID. If the task is incomplete, it becomes complete; if it is already complete, it becomes incomplete.

**Why this priority**: Marking tasks as done is the core value proposition of a to-do app. It completes the basic add-view-complete workflow.

**Independent Test**: Can be tested by adding a task, toggling its status, then viewing tasks to confirm the status changed.

**Acceptance Scenarios**:

1. **Given** task ID 1 exists and is incomplete, **When** the user selects "Toggle Status" and enters ID 1, **Then** the app displays "Task 'Buy groceries' marked as COMPLETE" and the task's status changes to complete.
2. **Given** task ID 1 exists and is complete, **When** the user selects "Toggle Status" and enters ID 1, **Then** the app displays "Task 'Buy groceries' marked as INCOMPLETE" and the task's status changes to incomplete.
3. **Given** no task with ID 99 exists, **When** the user selects "Toggle Status" and enters ID 99, **Then** the app displays "Task with ID 99 not found."
4. **Given** the app prompts for a task ID, **When** the user enters a non-numeric value like "abc", **Then** the app displays "Invalid input. Please enter a number."

---

### User Story 4 - Update Task Details (Priority: P4)

As a user, I want to update an existing task's title or description so that I can correct mistakes or add more detail. The app asks for the task ID, then shows the current title and description, and lets me enter new values. Pressing Enter without typing keeps the current value.

**Why this priority**: Updating is important but less critical than the core add-view-complete workflow. Users can delete and re-add as a workaround.

**Independent Test**: Can be tested by adding a task, selecting "Update Task", entering the ID, changing the title, and then viewing tasks to confirm the update.

**Acceptance Scenarios**:

1. **Given** task ID 1 exists with title "Buy groceries" and description "Milk, eggs", **When** the user selects "Update Task", enters ID 1, enters new title "Buy food", and presses Enter to keep the description, **Then** the app displays "Task updated successfully!" and the title changes to "Buy food" while the description remains "Milk, eggs".
2. **Given** task ID 1 exists, **When** the user selects "Update Task", enters ID 1, presses Enter for title (keep current), and enters new description "Milk, eggs, bread, butter", **Then** only the description updates.
3. **Given** no task with ID 99 exists, **When** the user selects "Update Task" and enters ID 99, **Then** the app displays "Task with ID 99 not found."

---

### User Story 5 - Delete a Task (Priority: P5)

As a user, I want to delete a task by its ID so that I can remove tasks I no longer need. The app asks for the task ID and confirms deletion. Deleted task IDs are not reused.

**Why this priority**: Deletion is the least critical CRUD operation for an MVP. Users can mark tasks as complete instead.

**Independent Test**: Can be tested by adding a task, selecting "Delete Task", entering the ID, confirming it is removed, and then viewing tasks to verify it no longer appears.

**Acceptance Scenarios**:

1. **Given** task ID 1 exists with title "Buy groceries", **When** the user selects "Delete Task" and enters ID 1, **Then** the app displays "Task 'Buy groceries' deleted." and the task no longer appears in the task list.
2. **Given** no task with ID 99 exists, **When** the user selects "Delete Task" and enters ID 99, **Then** the app displays "Task with ID 99 not found."
3. **Given** task ID 1 was deleted, **When** a new task is added, **Then** it receives the next sequential ID (e.g., ID 2), not ID 1.

---

### Edge Cases

- What happens when the user enters an invalid menu option (e.g., "7" or "hello")? The app displays "Invalid option. Please choose 1-6." and re-shows the menu.
- What happens when the user presses Ctrl+C? The app exits gracefully with a "Goodbye!" message.
- What happens when the user enters a negative number as a task ID? The app displays "Task with ID -1 not found."
- What happens when the task list is very large (100+ tasks)? The app displays all tasks without pagination (acceptable for Phase I in-memory app).
- What happens when the user enters only spaces as a task title? The app displays "Title cannot be empty" (whitespace-only is treated as empty).

## Clarifications

### Session 2026-02-09

- Q: Should delete require a confirmation prompt ("Are you sure?") before removing? → A: No — delete immediately without confirmation (simpler, faster for in-memory app).
- Q: Should there be a maximum length for task titles? → A: No limit — accept any non-empty string.
- Q: Should whitespace-only input (e.g., "   ") be treated as empty when entering a title? → A: Yes — whitespace-only input is rejected as empty (keeps current value during update, shows error during add).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST display a numbered main menu with options: Add Task, View All Tasks, Toggle Task Status, Update Task, Delete Task, and Exit.
- **FR-002**: System MUST assign a unique, auto-incrementing sequential integer ID to each new task starting from 1.
- **FR-003**: System MUST store tasks in memory (no file or database persistence required).
- **FR-004**: System MUST validate that task titles are non-empty and not whitespace-only when adding or updating. Whitespace-only input MUST be treated the same as empty input.
- **FR-005**: System MUST display appropriate error messages when a task ID is not found.
- **FR-006**: System MUST display appropriate error messages when non-numeric input is provided where a number is expected.
- **FR-007**: System MUST run in a continuous loop, returning to the main menu after each operation until the user selects Exit.
- **FR-008**: System MUST NOT reuse IDs of deleted tasks.
- **FR-009**: System MUST allow tasks to be created with an optional description (empty string if not provided).
- **FR-010**: System MUST display tasks with a visual completion indicator ([ ] for incomplete, [X] for complete).
- **FR-011**: System MUST delete tasks immediately without a confirmation prompt.
- **FR-012**: System MUST accept task titles of any length (no maximum limit) as long as they are non-empty and not whitespace-only.

### Key Entities

- **Task**: Represents a single to-do item. Attributes: unique integer ID, title (non-empty string), description (string, can be empty), completion status (complete or incomplete, defaults to incomplete).

### Assumptions

- The app is used by a single user in a single terminal session.
- Data does not persist between application runs (in-memory only).
- No concurrent access or multi-threading is needed.
- The task list fits comfortably in memory (no practical limit for Phase I).
- Menu interaction is text-based with numbered options.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task (with title and optional description) in under 15 seconds.
- **SC-002**: Users can view all their tasks in a clearly formatted, readable list.
- **SC-003**: Users can toggle a task's completion status in under 10 seconds.
- **SC-004**: Users can update a task's title or description while keeping unchanged fields intact.
- **SC-005**: Users can delete a task and confirm it no longer appears in the task list.
- **SC-006**: All invalid inputs (empty titles, non-existent IDs, non-numeric input) produce clear, helpful error messages instead of crashes.
- **SC-007**: The application runs continuously until the user explicitly chooses to exit.
