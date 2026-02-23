"""Task domain model — SQLModel table backed by PostgreSQL."""

import json
from datetime import date, datetime, timezone

from sqlalchemy import Column, Text, TypeDecorator
from sqlmodel import Field, SQLModel


class JSONList(TypeDecorator):
    """Store a Python list as a JSON string — works on both PostgreSQL and SQLite."""

    impl = Text
    cache_ok = True

    def process_bind_param(self, value: list[str] | None, dialect) -> str | None:
        if value is None:
            return "[]"
        return json.dumps(value)

    def process_result_value(self, value: str | None, dialect) -> list[str]:
        if value is None:
            return []
        return json.loads(value)


class Task(SQLModel, table=True):
    """The central domain entity representing a to-do item."""

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(min_length=1)
    description: str = Field(default="")
    status: str = Field(default="incomplete")
    priority: str = Field(default="medium")
    tags: list[str] = Field(
        default_factory=list,
        sa_column=Column(JSONList, nullable=False, server_default="[]"),
    )
    due_date: date | None = Field(default=None)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
