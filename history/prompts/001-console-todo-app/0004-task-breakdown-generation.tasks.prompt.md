---
id: 4
title: Task Breakdown Generation
stage: tasks
date: 2026-02-09
surface: agent
model: claude-opus-4-6
feature: 001-console-todo-app
branch: 001-console-todo-app
user: user
command: /sp.tasks
labels: ["tasks", "breakdown", "console", "todo"]
links:
  spec: specs/001-console-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-console-todo-app/tasks.md
tests:
  - none
---

## Prompt

/sp.tasks — Generate actionable, dependency-ordered task list from design artifacts for console-todo-app feature.

## Response snapshot

Generated tasks.md with 20 tasks across 8 phases:
- Phase 1 Setup: 4 tasks (T001-T004) — UV init, dependencies, directory structure
- Phase 2 Foundational: 4 tasks (T005-T008) — Task model, TaskStore service, unit tests
- Phase 3 US1 Add Task: 4 tasks (T009-T012) — Menu display, add handler, main loop, entry point
- Phase 4 US2 View Tasks: 1 task (T013) — View handler with formatted table
- Phase 5 US3 Toggle Status: 1 task (T014) — Toggle handler
- Phase 6 US4 Update Task: 1 task (T015) — Update handler with keep-current logic
- Phase 7 US5 Delete Task: 2 tasks (T016-T017) — Delete handler, exit wiring
- Phase 8 Polish: 3 tasks (T018-T020) — Ruff config, README, final validation

Total: 20 tasks. Parallel opportunities: 4 identified. Each user story independently testable with checkpoints.

## Outcome

- Impact: Complete implementation roadmap with 20 executable tasks
- Tests: Test tasks included in Phase 2 (T007, T008)
- Files: specs/001-console-todo-app/tasks.md (created)
- Next prompts: /sp.implement to execute all tasks
- Reflection: Tasks are granular enough for LLM execution. Foundational phase creates all shared components. US1 creates the CLI framework that US2-5 plug into.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Format validation PASS — all 20 tasks have checkbox, ID, labels, file paths
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to /sp.implement
