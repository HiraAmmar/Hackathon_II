# Research: Full-Stack Web Application

**Feature**: 002-fullstack-web-app
**Date**: 2026-02-09
**Status**: Complete

## Research Questions & Decisions

### 1. Backend Web Framework

**Decision**: FastAPI

**Rationale**: FastAPI is a modern Python web framework built on Starlette and Pydantic. It provides automatic request/response validation, auto-generated API docs (Swagger UI at /docs), async support, and native integration with SQLModel (both created by the same author). It is the simplest path from Python to a REST API.

**Alternatives considered**:
- Flask: Simpler but requires manual validation, no auto-docs, no native Pydantic integration
- Django REST Framework: Too heavyweight for a single-model todo app, complex setup
- Litestar: Good but smaller community, fewer beginner tutorials

### 2. ORM / Database Layer

**Decision**: SQLModel

**Rationale**: SQLModel combines SQLAlchemy (database operations) with Pydantic (data validation) into a single class definition. A SQLModel class is simultaneously a database table model AND a Pydantic validation model AND a FastAPI response schema. This eliminates the need to maintain separate model definitions. Created by the same author as FastAPI — seamless integration.

**Alternatives considered**:
- Raw SQL with psycopg2: Too error-prone, no validation, no Python objects
- SQLAlchemy alone: Requires separate Pydantic models for validation/serialization
- Tortoise ORM: Async-only, smaller community, less documentation
- Peewee: Simple but no Pydantic integration, manual serialization

### 3. Database Hosting

**Decision**: Neon Serverless PostgreSQL (free tier)

**Rationale**: Neon provides a managed PostgreSQL database accessible via a standard connection string. No server to install or manage. Free tier is sufficient for a learning project. The user has already created a Neon project and has the connection string.

**Alternatives considered**:
- Local PostgreSQL: Requires installation, platform-specific setup complexity
- SQLite: Simpler but doesn't teach real database patterns, no connection string experience
- Supabase: Also good but user already set up Neon

### 4. Frontend Framework

**Decision**: Next.js 14+ with App Router

**Rationale**: Next.js is the most popular React framework. App Router (introduced in Next.js 13) provides file-based routing, server components by default, and a clear project structure. For this project, we use client-side components with `"use client"` directive since the frontend needs interactivity (forms, filters, dynamic updates). Next.js provides built-in TypeScript support and development server with hot reload.

**Alternatives considered**:
- Plain React (Create React App): Deprecated, no built-in routing
- Vite + React: Good but requires manual routing setup
- Svelte/SvelteKit: Excellent but less mainstream, fewer learning resources
- Vue/Nuxt: Good alternative but React/Next.js has larger ecosystem

### 5. CSS Framework

**Decision**: Tailwind CSS

**Rationale**: Utility-first CSS framework that lets you style directly in JSX/TSX with class names. No separate CSS files to manage. Fast prototyping — you can build a complete UI without writing a single CSS rule. Built-in support for responsive design, dark mode, and common patterns. Ships with Next.js as an installation option.

**Alternatives considered**:
- Plain CSS/CSS Modules: More verbose, requires separate files
- Bootstrap: Opinionated design, heavier, class-based but not as flexible
- Chakra UI/Material UI: Component libraries are heavier dependencies for a simple app

### 6. Frontend-Backend Communication

**Decision**: Browser fetch() API

**Rationale**: fetch() is built into all modern browsers — no library needed. For a simple CRUD app with 6 endpoints, fetch() is sufficient. Keeps dependencies minimal per constitution principle V (Simplicity).

**Alternatives considered**:
- Axios: Popular but unnecessary dependency for simple requests
- SWR/React Query: Powerful caching/revalidation but overkill for single-user app
- tRPC: Type-safe but requires shared TypeScript backend, our backend is Python

### 7. Tags Storage Strategy

**Decision**: Store tags as a PostgreSQL ARRAY column (text[])

**Rationale**: PostgreSQL natively supports array columns. SQLModel/SQLAlchemy can map this to a Python list[str]. For a single-user app with simple tag filtering, array columns are simpler than a separate tags table with a many-to-many join. PostgreSQL's `ANY()` operator allows efficient filtering by tag value.

**Alternatives considered**:
- Separate Tag table + junction table: Normalized but overly complex for this use case
- JSON column: Works but loses type safety and query efficiency
- Comma-separated string: Fragile, hard to query, anti-pattern

### 8. CORS Configuration

**Decision**: Enable CORS on the FastAPI backend for localhost:3000

**Rationale**: The frontend (Next.js on port 3000) and backend (FastAPI on port 8000) run on different ports. Browsers block cross-origin requests by default. FastAPI's CORSMiddleware must explicitly allow requests from the frontend origin. In development, we allow localhost:3000.

**Alternatives considered**:
- Next.js API routes as proxy: Adds complexity, hides the REST API learning
- Same-port deployment: Requires custom server setup, not standard for development
