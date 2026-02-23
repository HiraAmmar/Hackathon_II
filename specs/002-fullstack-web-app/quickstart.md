# Quickstart: Full-Stack Web Application

**Feature**: 002-fullstack-web-app
**Date**: 2026-02-09

## Prerequisites

- Python 3.13+ installed
- UV package manager installed (`irm https://astral.sh/uv/install.ps1 | iex` on Windows)
- Node.js 18+ installed (for the frontend)
- A Neon database with connection string

## 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
uv sync

# Create .env file with your Neon connection string
# (Replace the URL with your actual Neon connection string)
echo DATABASE_URL=postgresql://user:pass@host/dbname?sslmode=require > .env

# Run the backend server
uv run uvicorn main:app --reload --port 8000
```

The API is now running at http://localhost:8000

- API docs (Swagger UI): http://localhost:8000/docs
- Health check: http://localhost:8000/api/tasks (returns [] if empty)

## 2. Frontend Setup

```bash
# Open a NEW terminal window
cd frontend

# Install Node.js dependencies
npm install

# Run the development server
npm run dev
```

The web app is now running at http://localhost:3000

## 3. Verify It Works

1. Open http://localhost:3000 in your browser
2. You should see the todo app with an empty task list ("No tasks yet")
3. Add a task using the form
4. The task should appear in the list
5. Try editing, toggling, and deleting tasks

## 4. Run Backend Tests

```bash
cd backend
uv run pytest -v
```

## Common Issues

**"Connection refused" on frontend**: Make sure the backend is running on port 8000 first.

**Database connection error**: Check your `.env` file has the correct Neon connection string. Make sure `?sslmode=require` is in the URL.

**"Module not found"**: Run `uv sync` in the backend/ directory or `npm install` in the frontend/ directory.

## Stopping the Servers

Press `Ctrl+C` in each terminal window to stop the backend and frontend servers.
