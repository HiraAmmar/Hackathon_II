const API_BASE = "http://localhost:8000/api/tasks";

export interface Task {
  id: number;
  title: string;
  description: string;
  status: string;
  priority: string;
  tags: string[];
  due_date: string | null;
  created_at: string;
  updated_at: string;
}

export interface TaskCreateData {
  title: string;
  description?: string;
  priority?: string;
  tags?: string[];
  due_date?: string | null;
}

export interface TaskUpdateData {
  title?: string;
  description?: string;
  priority?: string;
  tags?: string[];
  due_date?: string | null;
}

export interface FetchTasksParams {
  search?: string;
  status?: string;
  priority?: string;
  tag?: string;
  sort_by?: string;
  sort_order?: string;
}

export async function fetchTasks(params?: FetchTasksParams): Promise<Task[]> {
  const url = new URL(API_BASE);
  if (params) {
    Object.entries(params).forEach(([key, value]) => {
      if (value) url.searchParams.set(key, value);
    });
  }
  const res = await fetch(url.toString());
  if (!res.ok) throw new Error("Failed to fetch tasks");
  return res.json();
}

export async function fetchTask(id: number): Promise<Task> {
  const res = await fetch(`${API_BASE}/${id}`);
  if (!res.ok) throw new Error("Task not found");
  return res.json();
}

export async function createTask(data: TaskCreateData): Promise<Task> {
  const res = await fetch(API_BASE, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail?.[0]?.msg || "Failed to create task");
  }
  return res.json();
}

export async function updateTask(id: number, data: TaskUpdateData): Promise<Task> {
  const res = await fetch(`${API_BASE}/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail?.[0]?.msg || "Failed to update task");
  }
  return res.json();
}

export async function deleteTask(id: number): Promise<void> {
  const res = await fetch(`${API_BASE}/${id}`, { method: "DELETE" });
  if (!res.ok) throw new Error("Failed to delete task");
}

export async function toggleTask(id: number): Promise<Task> {
  const res = await fetch(`${API_BASE}/${id}/toggle`, { method: "PATCH" });
  if (!res.ok) throw new Error("Failed to toggle task");
  return res.json();
}
