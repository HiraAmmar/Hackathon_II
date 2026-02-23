# Evolution of Todo

A to-do app evolving from a Python console application to a cloud-native AI chatbot on Kubernetes.

**Current Phase**: Phase II — Full-Stack Web Application

---

## Phase II: Full-Stack Web App

A REST API backend (FastAPI + SQLModel + Neon PostgreSQL) with a React frontend (Next.js + Tailwind CSS).

### Features

- Full CRUD: add, view, edit, toggle, delete tasks
- Priorities (high / medium / low) with color indicators
- Tags with badge display
- Due dates with overdue warnings
- Search by keyword in title/description
- Filter by status, priority, or tag
- Sort by creation date, due date, priority, or title
- Data persists in Neon PostgreSQL database

### Prerequisites

- Python 3.13+
- [UV](https://docs.astral.sh/uv/) package manager
- [Node.js](https://nodejs.org/) 18+
- A [Neon](https://neon.tech) database (free tier)

### Backend Setup

```bash
cd backend
uv sync

# Copy .env.example to .env and add your Neon connection string
cp .env.example .env
# Edit .env and set DATABASE_URL=postgresql://...

# Start the API server
uv run uvicorn main:app --reload
```

The API runs at http://localhost:8000. Interactive docs at http://localhost:8000/docs.

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at http://localhost:3000.

### Run Backend Tests

```bash
cd backend
uv run pytest -v
```

### Run Linter

```bash
cd backend
uv run ruff check src/ tests/
```

### Project Structure

```
backend/
├── src/
│   ├── models/task.py           # SQLModel Task entity
│   ├── services/task_service.py # Database CRUD operations
│   ├── api/routes/tasks.py      # FastAPI REST endpoints
│   └── db/connection.py         # Neon DB connection
├── tests/                       # pytest test suite (35 tests)
├── main.py                      # FastAPI app entry point
└── pyproject.toml

frontend/
├── src/app/
│   ├── page.tsx                 # Main todo page
│   ├── components/
│   │   ├── TaskList.tsx         # Task display with priority/tags
│   │   ├── TaskForm.tsx         # Add/edit form
│   │   └── FilterBar.tsx        # Search, filter, sort controls
│   └── lib/api.ts               # Backend API client
├── package.json
└── next.config.js
```

---

## Phase I: Console App (Archived)

The original in-memory Python console app lives in the root `src/` and `tests/` directories.

```bash
# Run Phase I console app
uv run python -m src.cli

# Run Phase I tests
uv run pytest tests/
```
