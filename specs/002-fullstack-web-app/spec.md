# Feature Specification: Full-Stack Web Application

**Feature Branch**: `002-fullstack-web-app`
**Created**: 2026-02-09
**Status**: Draft
**Input**: User description: "A full-stack web application for managing to-do tasks. The backend is a REST API that stores tasks in a PostgreSQL database. The frontend is a web page where users manage tasks through a browser instead of a terminal. Tasks now support priorities (high, medium, low), tags/categories (like work, home, personal), due dates, and automatic timestamps for when tasks are created and updated. The API supports listing all tasks with search (by keyword in title/description), filtering (by status, priority, tag), and sorting (by due date, priority, or alphabetically by title). The frontend displays tasks in a list with visual priority indicators and tag badges, provides a form to add and edit tasks, and includes controls for searching, filtering, and sorting. All 5 basic operations from Phase I are preserved: add, view, toggle completion, update, and delete. Data persists in the database across application restarts."

## Clarifications

### Session 2026-02-09

- Q: How should completed tasks appear in the frontend list? → A: Completed tasks show with strikethrough text and muted/grey styling, remain in the same list.
- Q: Where does the tag filter dropdown get its list of available tags? → A: Dynamically collected from all existing tasks (no separate tag management needed).
- Q: What is the default sort order when the page first loads? → A: Creation date descending (newest tasks first).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Backend API with Database Persistence (Priority: P1)

As a developer or API consumer, I can interact with a REST API that stores and retrieves tasks from a PostgreSQL database so that task data persists across application restarts and can be consumed by any client.

**Why this priority**: The backend API and database are the foundation of the entire web application. Without a working API and persistent storage, no other feature (frontend, priorities, search) can function. This is the MVP — even without a visual frontend, the API alone delivers value.

**Independent Test**: Can be fully tested by sending HTTP requests (e.g., using curl or a browser) to create, read, update, toggle, and delete tasks. Restarting the server and confirming tasks still exist proves persistence.

**Acceptance Scenarios**:

1. **Given** the API server is running, **When** I send a POST request with a task title, **Then** the system creates a new task in the database and returns the task with an auto-generated ID, default status "incomplete", default priority "medium", empty tags, null due date, and auto-set created/updated timestamps.
2. **Given** tasks exist in the database, **When** I send a GET request to the tasks list endpoint, **Then** the system returns all tasks with their full details (id, title, description, status, priority, tags, due_date, created_at, updated_at).
3. **Given** a task exists with a known ID, **When** I send a GET request for that specific task, **Then** the system returns the full details of that single task.
4. **Given** a task exists, **When** I send a PATCH request with updated fields (title, description, priority, tags, due_date), **Then** the system updates only the provided fields, updates the updated_at timestamp, and returns the modified task.
5. **Given** a task exists with status "incomplete", **When** I send a toggle request, **Then** the status changes to "complete" and the updated_at timestamp refreshes.
6. **Given** a task exists with status "complete", **When** I send a toggle request, **Then** the status changes back to "incomplete" and the updated_at timestamp refreshes.
7. **Given** a task exists, **When** I send a DELETE request for that task, **Then** the task is permanently removed from the database and subsequent GET requests for that ID return a "not found" error.
8. **Given** I request a task ID that does not exist, **When** the API processes the request, **Then** it returns a "not found" error with an appropriate message.
9. **Given** I send a POST request with an empty or whitespace-only title, **When** the API processes it, **Then** it returns a validation error rejecting the request.
10. **Given** tasks exist in the database and the server is stopped and restarted, **When** I send a GET request after restart, **Then** all previously created tasks are still present.

---

### User Story 2 - Frontend Task List and CRUD Operations (Priority: P2)

As a user, I can open a web page in my browser to view, add, edit, toggle, and delete tasks instead of using the terminal, so that managing tasks is more visual and intuitive.

**Why this priority**: The frontend transforms the API into a usable product. While the API works alone, most users expect a visual interface. This story delivers the browser-based experience that makes the app accessible to non-technical users.

**Independent Test**: Can be tested by opening the web page in a browser, adding a task through the form, seeing it appear in the list, editing it, toggling its completion, and deleting it. All changes should persist after refreshing the page.

**Acceptance Scenarios**:

1. **Given** the frontend and backend are both running, **When** a user opens the web page, **Then** they see a list of all existing tasks sorted by creation date descending (newest first), or a friendly "no tasks yet" message if empty.
2. **Given** the web page is open, **When** a user fills in the task form with a title and optionally a description, and clicks the add button, **Then** the new task appears in the list without needing a page refresh.
3. **Given** tasks are displayed in the list, **When** a user clicks the edit action on a task, **Then** a form appears pre-filled with the task's current details, allowing them to modify and save changes.
4. **Given** a task is displayed, **When** a user clicks the toggle/checkbox, **Then** the task's completion status flips (incomplete ↔ complete) and the visual display updates immediately — completed tasks show with strikethrough text and muted/grey styling while remaining in the same list position.
5. **Given** a task is displayed, **When** a user clicks the delete action, **Then** the task is removed from the list immediately.
6. **Given** a user has made changes (add/edit/toggle/delete), **When** they refresh the browser page, **Then** all changes are still reflected because they were saved to the backend.
7. **Given** the backend is unavailable, **When** a user tries to perform an action, **Then** the frontend displays a user-friendly error message instead of crashing.

---

### User Story 3 - Priorities, Tags, and Due Dates (Priority: P3)

As a user, I can assign a priority level (high, medium, low), add tags (like "work", "home", "personal"), and set a due date on tasks so that I can organize and categorize my work effectively.

**Why this priority**: Priorities and tags add organizational power beyond a simple checklist. This story builds on the working CRUD (US1 + US2) to make the app genuinely useful for managing real workloads.

**Independent Test**: Can be tested by creating tasks with different priorities and tags, verifying the visual indicators (color coding for priority, badge labels for tags) render correctly, and confirming due dates display in a human-readable format.

**Acceptance Scenarios**:

1. **Given** the add/edit task form is displayed, **When** a user selects a priority (high, medium, or low), **Then** the task is saved with that priority and displayed with a visual indicator (e.g., color or icon distinguishing high from medium from low).
2. **Given** the add/edit task form is displayed, **When** a user types one or more tags (comma-separated), **Then** the tags are saved with the task and displayed as distinct badges/labels on the task in the list.
3. **Given** the add/edit task form is displayed, **When** a user selects a due date using a date picker, **Then** the due date is saved and displayed on the task in a human-readable format.
4. **Given** a task was created without specifying priority, tags, or due date, **When** it is displayed, **Then** the priority defaults to "medium", tags are empty (no badges shown), and due date shows as "No due date".
5. **Given** a task has a due date that has passed, **When** it is displayed, **Then** it shows a visual indicator that the task is overdue (e.g., red text or warning icon).

---

### User Story 4 - Search, Filter, and Sort (Priority: P4)

As a user, I can search for tasks by keyword, filter them by status/priority/tag, and sort them by different criteria so that I can quickly find and organize specific tasks when my list grows large.

**Why this priority**: Search and filter become essential as the task list grows. This story adds the final layer of usability but depends on all prior stories being complete — you need tasks with priorities and tags before filtering by them makes sense.

**Independent Test**: Can be tested by creating 10+ tasks with varying titles, priorities, tags, and statuses, then using the search box to find specific ones, applying filters to narrow the list, and clicking sort options to reorder results.

**Acceptance Scenarios**:

1. **Given** tasks exist with various titles and descriptions, **When** a user types a keyword in the search box, **Then** only tasks whose title or description contains that keyword are displayed (case-insensitive).
2. **Given** tasks exist with different statuses, **When** a user selects a status filter (all, incomplete, complete), **Then** only tasks matching that status are shown.
3. **Given** tasks exist with different priorities, **When** a user selects a priority filter (all, high, medium, low), **Then** only tasks matching that priority are shown.
4. **Given** tasks exist with various tags, **When** a user opens the tag filter dropdown, **Then** it displays a list of all unique tags dynamically collected from existing tasks, and selecting one shows only tasks that have that specific tag.
5. **Given** tasks are displayed, **When** a user selects "Sort by due date", **Then** tasks are reordered with earliest due dates first (tasks without due dates appear at the end).
6. **Given** tasks are displayed, **When** a user selects "Sort by priority", **Then** tasks are reordered with high priority first, then medium, then low.
7. **Given** tasks are displayed, **When** a user selects "Sort by title", **Then** tasks are reordered alphabetically by title (A-Z).
8. **Given** a user has applied a search keyword and a priority filter simultaneously, **When** the results are displayed, **Then** only tasks matching both the keyword AND the priority are shown (filters combine with AND logic).
9. **Given** a user has applied filters, **When** they clear all filters, **Then** the full unfiltered task list is displayed again.

---

### Edge Cases

- What happens when a user creates a task with a title longer than 500 characters? The system accepts it but the frontend truncates display with ellipsis.
- How does the system handle special characters in task titles (quotes, angle brackets, emoji)? They are stored and displayed correctly without breaking the UI or causing security issues.
- What happens when two browser tabs are open and one deletes a task? The other tab shows stale data until the user refreshes or performs an action that re-fetches from the API.
- How does the system handle network timeouts between frontend and backend? The frontend shows a loading indicator during requests and displays a timeout error message if the backend doesn't respond within 10 seconds.
- What happens when the database connection is lost? The API returns a server error with an appropriate message; the frontend displays "Service temporarily unavailable."
- What happens if a user enters invalid tag names (empty strings, extremely long tags)? Empty tags are silently ignored; tags longer than 50 characters are rejected with a validation error.
- What happens when sorting with mixed null/non-null due dates? Tasks without due dates are placed at the end regardless of sort direction.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a REST API with endpoints for creating, reading, updating, toggling, and deleting tasks.
- **FR-002**: System MUST persist all task data in a PostgreSQL database so data survives server restarts.
- **FR-003**: System MUST auto-generate sequential integer IDs for new tasks.
- **FR-004**: System MUST auto-set `created_at` timestamp when a task is created and auto-update `updated_at` timestamp on every modification.
- **FR-005**: System MUST support a `priority` field on tasks with allowed values: "high", "medium", "low" (default: "medium").
- **FR-006**: System MUST support a `tags` field on tasks as a list of text labels (default: empty list).
- **FR-007**: System MUST support an optional `due_date` field on tasks (default: null/none).
- **FR-008**: System MUST validate that task titles are non-empty and not whitespace-only.
- **FR-009**: System MUST validate that tags are non-empty strings no longer than 50 characters each.
- **FR-010**: System MUST support searching tasks by keyword across title and description fields (case-insensitive).
- **FR-011**: System MUST support filtering tasks by status, priority, and tag individually or in combination (AND logic).
- **FR-012**: System MUST support sorting tasks by due date, priority, or title alphabetically.
- **FR-013**: System MUST return appropriate error responses with meaningful messages for invalid requests (e.g., missing title, task not found, invalid priority value).
- **FR-014**: System MUST provide a web-based frontend that displays all tasks in a list view.
- **FR-015**: Frontend MUST provide a form for adding new tasks with fields for title, description, priority, tags, and due date.
- **FR-016**: Frontend MUST provide inline or modal editing for existing tasks.
- **FR-017**: Frontend MUST allow toggling task completion with a single click (checkbox or button).
- **FR-018**: Frontend MUST allow deleting tasks with a single action.
- **FR-019**: Frontend MUST display priority as a visual indicator (color-coded or icon-based).
- **FR-020**: Frontend MUST display tags as distinct badge/label elements.
- **FR-021**: Frontend MUST display overdue tasks (past due date, still incomplete) with a visual warning.
- **FR-022**: Frontend MUST provide search, filter, and sort controls that update the displayed list without full page reload.
- **FR-023**: Frontend MUST display user-friendly error messages when the backend is unreachable or returns errors.
- **FR-024**: All five Phase I operations (add, view, toggle, update, delete) MUST be preserved and functional through both the API and frontend.
- **FR-025**: Frontend MUST display completed tasks with strikethrough text and muted/grey styling, keeping them in the same list (not hidden or moved to a separate section).
- **FR-026**: Frontend tag filter MUST dynamically populate its options from all unique tags present across existing tasks (no predefined or separately managed tag list).
- **FR-027**: System MUST default to sorting tasks by creation date descending (newest first) when no sort option is explicitly selected.

### Key Entities

- **Task**: The central domain entity representing a to-do item. Key attributes: unique ID, title (required), description (optional), completion status (incomplete/complete), priority (high/medium/low), tags (list of labels), due date (optional), creation timestamp, last-updated timestamp.
- **TaskStatus**: The completion state of a task — either "incomplete" or "complete". Toggling switches between these two states.
- **Priority**: A categorization of task urgency — "high", "medium", or "low". Used for visual indicators and filtering/sorting.
- **Tag**: A text label for categorizing tasks (e.g., "work", "home", "personal"). A task can have zero or more tags.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create a task through the web interface in under 30 seconds (fill form + click add + see result).
- **SC-002**: All task data persists after stopping and restarting the backend server — zero data loss on restart.
- **SC-003**: Users can find a specific task among 50+ tasks using search in under 5 seconds.
- **SC-004**: All 5 original operations (add, view, toggle, update, delete) work through both the API and the frontend.
- **SC-005**: Priority indicators are visually distinguishable at a glance (users can identify high vs. medium vs. low without reading text).
- **SC-006**: Tags display as distinct, readable badges that clearly show task categorization.
- **SC-007**: The frontend handles backend errors gracefully — no blank screens, crashes, or cryptic error messages.

## Assumptions

- The application is single-user (no authentication or multi-user support needed in Phase II).
- The PostgreSQL database is hosted on Neon Serverless (free tier) and accessible via connection string.
- The backend and frontend run on separate local ports during development (backend on port 8000, frontend on port 3000).
- The frontend communicates with the backend over HTTP (no WebSocket or real-time sync needed).
- Task deletion is permanent and immediate — no soft delete or trash/undo mechanism.
- Tag values are free-form text entered by the user (no predefined tag list).
- The Phase I console CLI (`src/`) remains in the project but is deprecated and not modified.
