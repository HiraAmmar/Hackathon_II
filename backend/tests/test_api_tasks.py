"""API tests for task CRUD endpoints."""

from fastapi.testclient import TestClient

# --- T013: Create + Get + List ---


def test_create_task_with_defaults(client: TestClient) -> None:
    """POST /api/tasks with just a title should create task with defaults."""
    response = client.post("/api/tasks", json={"title": "Buy groceries"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Buy groceries"
    assert data["description"] == ""
    assert data["status"] == "incomplete"
    assert data["priority"] == "medium"
    assert data["tags"] == []
    assert data["due_date"] is None
    assert data["created_at"] is not None
    assert data["updated_at"] is not None
    assert data["id"] is not None


def test_create_task_with_all_fields(client: TestClient) -> None:
    """POST /api/tasks with all fields should store them."""
    response = client.post(
        "/api/tasks",
        json={
            "title": "Full task",
            "description": "A detailed description",
            "priority": "high",
            "tags": ["work", "urgent"],
            "due_date": "2026-03-15",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Full task"
    assert data["description"] == "A detailed description"
    assert data["priority"] == "high"
    assert data["tags"] == ["work", "urgent"]
    assert data["due_date"] == "2026-03-15"


def test_get_task_by_id(client: TestClient) -> None:
    """GET /api/tasks/{id} should return the specific task."""
    create = client.post("/api/tasks", json={"title": "Find me"})
    task_id = create.json()["id"]

    response = client.get(f"/api/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Find me"


def test_list_tasks_returns_all(client: TestClient) -> None:
    """GET /api/tasks should return all tasks."""
    client.post("/api/tasks", json={"title": "Task 1"})
    client.post("/api/tasks", json={"title": "Task 2"})
    client.post("/api/tasks", json={"title": "Task 3"})

    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_list_tasks_empty(client: TestClient) -> None:
    """GET /api/tasks with no tasks should return empty list."""
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.json() == []


# --- T014: Update + Delete + Toggle ---


def test_update_task_partial(client: TestClient) -> None:
    """PATCH /api/tasks/{id} should update only provided fields."""
    create = client.post("/api/tasks", json={"title": "Original"})
    task_id = create.json()["id"]

    response = client.patch(f"/api/tasks/{task_id}", json={"title": "Updated"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated"
    assert data["description"] == ""  # unchanged


def test_update_task_priority_and_tags(client: TestClient) -> None:
    """PATCH should update priority and tags."""
    create = client.post("/api/tasks", json={"title": "Task"})
    task_id = create.json()["id"]

    response = client.patch(
        f"/api/tasks/{task_id}",
        json={
            "priority": "high",
            "tags": ["work"],
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["priority"] == "high"
    assert data["tags"] == ["work"]


def test_delete_task(client: TestClient) -> None:
    """DELETE /api/tasks/{id} should remove the task."""
    create = client.post("/api/tasks", json={"title": "Delete me"})
    task_id = create.json()["id"]

    response = client.delete(f"/api/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted"

    # Verify task is gone
    get_response = client.get(f"/api/tasks/{task_id}")
    assert get_response.status_code == 404


def test_toggle_task_incomplete_to_complete(client: TestClient) -> None:
    """PATCH /api/tasks/{id}/toggle should flip incomplete to complete."""
    create = client.post("/api/tasks", json={"title": "Toggle me"})
    task_id = create.json()["id"]
    assert create.json()["status"] == "incomplete"

    response = client.patch(f"/api/tasks/{task_id}/toggle")
    assert response.status_code == 200
    assert response.json()["status"] == "complete"


def test_toggle_task_complete_to_incomplete(client: TestClient) -> None:
    """PATCH /api/tasks/{id}/toggle should flip complete back to incomplete."""
    create = client.post("/api/tasks", json={"title": "Toggle twice"})
    task_id = create.json()["id"]

    client.patch(f"/api/tasks/{task_id}/toggle")  # incomplete -> complete
    response = client.patch(f"/api/tasks/{task_id}/toggle")  # complete -> incomplete
    assert response.status_code == 200
    assert response.json()["status"] == "incomplete"


def test_update_refreshes_updated_at(client: TestClient) -> None:
    """PATCH should update the updated_at timestamp."""
    create = client.post("/api/tasks", json={"title": "Timestamp check"})
    task_id = create.json()["id"]
    original_updated = create.json()["updated_at"]

    import time

    time.sleep(0.05)

    response = client.patch(f"/api/tasks/{task_id}", json={"title": "Changed"})
    assert response.json()["updated_at"] >= original_updated


# --- T015: Error cases ---


def test_get_nonexistent_task_returns_404(client: TestClient) -> None:
    """GET /api/tasks/999 should return 404."""
    response = client.get("/api/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_delete_nonexistent_task_returns_404(client: TestClient) -> None:
    """DELETE /api/tasks/999 should return 404."""
    response = client.delete("/api/tasks/999")
    assert response.status_code == 404


def test_toggle_nonexistent_task_returns_404(client: TestClient) -> None:
    """PATCH /api/tasks/999/toggle should return 404."""
    response = client.patch("/api/tasks/999/toggle")
    assert response.status_code == 404


def test_update_nonexistent_task_returns_404(client: TestClient) -> None:
    """PATCH /api/tasks/999 should return 404."""
    response = client.patch("/api/tasks/999", json={"title": "Nope"})
    assert response.status_code == 404


def test_create_task_empty_title_returns_422(client: TestClient) -> None:
    """POST /api/tasks with empty title should return 422."""
    response = client.post("/api/tasks", json={"title": ""})
    assert response.status_code == 422


def test_create_task_whitespace_title_returns_422(client: TestClient) -> None:
    """POST /api/tasks with whitespace-only title should return 422."""
    response = client.post("/api/tasks", json={"title": "   "})
    assert response.status_code == 422


def test_create_task_invalid_priority_returns_422(client: TestClient) -> None:
    """POST /api/tasks with invalid priority should return 422."""
    response = client.post("/api/tasks", json={"title": "Test", "priority": "urgent"})
    assert response.status_code == 422


def test_create_task_tag_too_long_returns_422(client: TestClient) -> None:
    """POST /api/tasks with a tag longer than 50 chars should return 422."""
    long_tag = "a" * 51
    response = client.post("/api/tasks", json={"title": "Test", "tags": [long_tag]})
    assert response.status_code == 422


# --- T030: Search, Filter, and Sort ---


def test_search_by_keyword_in_title(client: TestClient) -> None:
    """GET /api/tasks?search=grocer should match title containing 'groceries'."""
    client.post("/api/tasks", json={"title": "Buy groceries"})
    client.post("/api/tasks", json={"title": "Read a book"})

    response = client.get("/api/tasks?search=grocer")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Buy groceries"


def test_search_by_keyword_in_description(client: TestClient) -> None:
    """GET /api/tasks?search=milk should match description."""
    client.post("/api/tasks", json={"title": "Shopping", "description": "Buy milk and eggs"})
    client.post("/api/tasks", json={"title": "Coding", "description": "Fix the bug"})

    response = client.get("/api/tasks?search=milk")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Shopping"


def test_search_case_insensitive(client: TestClient) -> None:
    """Search should be case-insensitive."""
    client.post("/api/tasks", json={"title": "Buy GROCERIES"})

    response = client.get("/api/tasks?search=groceries")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_status(client: TestClient) -> None:
    """GET /api/tasks?status=complete should return only complete tasks."""
    create = client.post("/api/tasks", json={"title": "Done task"})
    client.patch(f"/api/tasks/{create.json()['id']}/toggle")
    client.post("/api/tasks", json={"title": "Pending task"})

    response = client.get("/api/tasks?status=complete")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Done task"


def test_filter_by_priority(client: TestClient) -> None:
    """GET /api/tasks?priority=high should return only high priority tasks."""
    client.post("/api/tasks", json={"title": "Urgent", "priority": "high"})
    client.post("/api/tasks", json={"title": "Normal", "priority": "medium"})

    response = client.get("/api/tasks?priority=high")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Urgent"


def test_filter_by_tag(client: TestClient) -> None:
    """GET /api/tasks?tag=work should return only tasks with that tag."""
    client.post("/api/tasks", json={"title": "Office task", "tags": ["work"]})
    client.post("/api/tasks", json={"title": "Home task", "tags": ["home"]})

    response = client.get("/api/tasks?tag=work")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Office task"


def test_sort_by_title_ascending(client: TestClient) -> None:
    """GET /api/tasks?sort_by=title&sort_order=asc should sort A-Z."""
    client.post("/api/tasks", json={"title": "Charlie"})
    client.post("/api/tasks", json={"title": "Alpha"})
    client.post("/api/tasks", json={"title": "Bravo"})

    response = client.get("/api/tasks?sort_by=title&sort_order=asc")
    assert response.status_code == 200
    titles = [t["title"] for t in response.json()]
    assert titles == ["Alpha", "Bravo", "Charlie"]


def test_sort_by_priority(client: TestClient) -> None:
    """GET /api/tasks?sort_by=priority&sort_order=asc should sort high < low < medium."""
    client.post("/api/tasks", json={"title": "Low", "priority": "low"})
    client.post("/api/tasks", json={"title": "High", "priority": "high"})
    client.post("/api/tasks", json={"title": "Med", "priority": "medium"})

    response = client.get("/api/tasks?sort_by=priority&sort_order=asc")
    assert response.status_code == 200
    priorities = [t["priority"] for t in response.json()]
    assert priorities == ["high", "low", "medium"]


def test_combined_filters(client: TestClient) -> None:
    """Combining search + priority filter should use AND logic."""
    client.post("/api/tasks", json={"title": "Buy groceries", "priority": "high"})
    client.post("/api/tasks", json={"title": "Buy books", "priority": "low"})
    client.post("/api/tasks", json={"title": "Read news", "priority": "high"})

    response = client.get("/api/tasks?search=buy&priority=high")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["title"] == "Buy groceries"


def test_default_sort_order(client: TestClient) -> None:
    """Default sort should be by created_at descending (newest first)."""
    client.post("/api/tasks", json={"title": "First"})
    import time

    time.sleep(0.05)
    client.post("/api/tasks", json={"title": "Second"})

    response = client.get("/api/tasks")
    assert response.status_code == 200
    titles = [t["title"] for t in response.json()]
    assert titles == ["Second", "First"]
