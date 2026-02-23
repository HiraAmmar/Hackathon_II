# API Contract: Task REST Endpoints

**Base URL**: `http://localhost:8000`
**Content-Type**: `application/json`

## Endpoints

### 1. List Tasks

```
GET /api/tasks
```

**Query Parameters** (all optional):

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| search | string | Case-insensitive keyword search in title and description | `?search=grocery` |
| status | string | Filter by status: "incomplete" or "complete" | `?status=incomplete` |
| priority | string | Filter by priority: "high", "medium", or "low" | `?priority=high` |
| tag | string | Filter by tag (exact match) | `?tag=work` |
| sort_by | string | Sort field: "created_at" (default), "due_date", "priority", "title" | `?sort_by=priority` |
| sort_order | string | Sort direction: "desc" (default), "asc" | `?sort_order=asc` |

**Response 200**:
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": "incomplete",
    "priority": "high",
    "tags": ["home", "errands"],
    "due_date": "2026-02-15",
    "created_at": "2026-02-09T10:30:00Z",
    "updated_at": "2026-02-09T10:30:00Z"
  }
]
```

**Filters combine with AND logic**: `?status=incomplete&priority=high&search=buy` returns only tasks that are incomplete AND high priority AND contain "buy" in title/description.

**Default sort**: `created_at` descending (newest first) when no `sort_by` specified.

---

### 2. Get Single Task

```
GET /api/tasks/{id}
```

**Response 200**: Single task object (same shape as list item above).

**Response 404**:
```json
{
  "detail": "Task not found"
}
```

---

### 3. Create Task

```
POST /api/tasks
```

**Request Body**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "priority": "high",
  "tags": ["home", "errands"],
  "due_date": "2026-02-15"
}
```

| Field | Required | Default |
|-------|----------|---------|
| title | Yes | — |
| description | No | "" |
| priority | No | "medium" |
| tags | No | [] |
| due_date | No | null |

**Response 201**: Created task object with auto-generated id, status "incomplete", and auto-set created_at/updated_at.

**Response 422** (validation error):
```json
{
  "detail": [
    {
      "msg": "Title must not be empty",
      "type": "value_error"
    }
  ]
}
```

Validation rules:
- title: non-empty, not whitespace-only
- priority: must be "high", "medium", or "low"
- tags: each tag must be non-empty, max 50 characters
- due_date: valid date format (YYYY-MM-DD) or null

---

### 4. Update Task

```
PATCH /api/tasks/{id}
```

**Request Body** (partial update — only include fields to change):
```json
{
  "title": "Buy groceries and snacks",
  "priority": "medium",
  "tags": ["home"],
  "due_date": "2026-02-20"
}
```

| Field | Can Update |
|-------|-----------|
| title | Yes |
| description | Yes |
| priority | Yes |
| tags | Yes (replaces entire list) |
| due_date | Yes (set to null to clear) |
| status | No (use toggle endpoint) |
| id | No |
| created_at | No |
| updated_at | No (auto-updated) |

**Response 200**: Updated task object with refreshed updated_at.

**Response 404**: `{"detail": "Task not found"}`

**Response 422**: Validation error (same format as create).

---

### 5. Delete Task

```
DELETE /api/tasks/{id}
```

**Response 200**:
```json
{
  "message": "Task deleted",
  "task": { ... }
}
```

**Response 404**: `{"detail": "Task not found"}`

---

### 6. Toggle Task Status

```
PATCH /api/tasks/{id}/toggle
```

No request body needed. Flips status: incomplete ↔ complete.

**Response 200**: Updated task object with toggled status and refreshed updated_at.

**Response 404**: `{"detail": "Task not found"}`

---

## Error Response Format

All errors follow FastAPI's standard format:

**404 Not Found**:
```json
{"detail": "Task not found"}
```

**422 Validation Error**:
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "Title must not be empty",
      "type": "value_error"
    }
  ]
}
```

**500 Internal Server Error** (database unavailable):
```json
{"detail": "Internal server error"}
```

## CORS Configuration

- Allowed origins: `http://localhost:3000` (Next.js dev server)
- Allowed methods: GET, POST, PATCH, DELETE
- Allowed headers: Content-Type
