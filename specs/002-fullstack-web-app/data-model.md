# Data Model: Full-Stack Web Application

**Feature**: 002-fullstack-web-app
**Date**: 2026-02-09

## Entities

### Task (Primary Entity)

The central domain entity. Evolves from Phase I's Python dataclass to a SQLModel table backed by PostgreSQL.

| Field | Type | Required | Default | Constraints |
|-------|------|----------|---------|-------------|
| id | Integer | Auto-generated | Auto-increment (SERIAL) | Primary key, unique, immutable |
| title | String | Yes | — | Non-empty, not whitespace-only |
| description | String | No | "" (empty string) | Free text |
| status | String (enum) | No | "incomplete" | Must be "incomplete" or "complete" |
| priority | String (enum) | No | "medium" | Must be "high", "medium", or "low" |
| tags | List of strings | No | [] (empty list) | Each tag: non-empty, max 50 characters |
| due_date | Date | No | null | Valid date or null |
| created_at | DateTime | Auto-set | Current UTC timestamp | Set once at creation, immutable |
| updated_at | DateTime | Auto-set | Current UTC timestamp | Updated on every modification |

### TaskStatus (Value Object / Enum)

| Value | Meaning |
|-------|---------|
| "incomplete" | Task has not been finished |
| "complete" | Task has been finished |

Toggle operation: incomplete ↔ complete (bidirectional).

### Priority (Value Object / Enum)

| Value | Sort Order | Visual Indicator |
|-------|-----------|-----------------|
| "high" | 1 (first) | Red color coding |
| "medium" | 2 | Yellow/amber color coding |
| "low" | 3 (last) | Green/blue color coding |

### Tag (Embedded Value)

Tags are stored as a PostgreSQL text array (`text[]`) on the Task row. Not a separate entity.

**Validation rules**:
- Each tag must be a non-empty string
- Each tag must be 50 characters or fewer
- Empty strings are silently filtered out
- Duplicate tags within a task are allowed (no dedup enforced)

## State Transitions

```
Task Lifecycle:
  [Created] → status: "incomplete", priority: "medium", tags: [], due_date: null
      │
      ├── Toggle → status: "complete"
      │     │
      │     └── Toggle → status: "incomplete" (can toggle back)
      │
      ├── Update → any field except id, created_at
      │
      └── Delete → permanently removed
```

## Relationships

- **Task ↔ Tags**: One-to-many embedded (array column, not a join table)
- **Task ↔ Priority**: One-to-one (enum field on Task)
- **Task ↔ Status**: One-to-one (enum field on Task)

No separate tables for tags, priorities, or statuses. All data lives on the Task row.

## Database Schema (PostgreSQL)

```sql
CREATE TABLE task (
    id SERIAL PRIMARY KEY,
    title VARCHAR NOT NULL,
    description VARCHAR NOT NULL DEFAULT '',
    status VARCHAR NOT NULL DEFAULT 'incomplete',
    priority VARCHAR NOT NULL DEFAULT 'medium',
    tags TEXT[] NOT NULL DEFAULT '{}',
    due_date DATE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);
```

## Evolution from Phase I

| Field | Phase I | Phase II | Change |
|-------|---------|----------|--------|
| id | int (in-memory counter) | SERIAL (DB auto-increment) | Storage mechanism changed |
| title | str | VARCHAR NOT NULL | Same concept, DB-backed |
| description | str (default "") | VARCHAR NOT NULL DEFAULT '' | Same |
| status | TaskStatus enum | VARCHAR ("incomplete"/"complete") | String-based for DB compatibility |
| priority | — | VARCHAR DEFAULT 'medium' | **NEW** |
| tags | — | TEXT[] DEFAULT '{}' | **NEW** |
| due_date | — | DATE (nullable) | **NEW** |
| created_at | — | TIMESTAMP WITH TIME ZONE | **NEW** |
| updated_at | — | TIMESTAMP WITH TIME ZONE | **NEW** |

All new fields have defaults — backward compatible per constitution principle IV.
