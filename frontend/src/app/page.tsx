"use client";

import { useState, useEffect, useCallback } from "react";
import {
  Task,
  TaskCreateData,
  TaskUpdateData,
  FetchTasksParams,
  fetchTasks,
  createTask,
  updateTask,
  deleteTask,
  toggleTask,
} from "./lib/api";
import TaskList from "./components/TaskList";
import TaskForm from "./components/TaskForm";
import FilterBar from "./components/FilterBar";

export default function Home() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [filters, setFilters] = useState<FetchTasksParams>({});

  const loadTasks = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await fetchTasks(filters);
      setTasks(data);
    } catch {
      setError("Unable to connect to the server. Make sure the backend is running on port 8000.");
    } finally {
      setLoading(false);
    }
  }, [filters]);

  useEffect(() => {
    loadTasks();
  }, [loadTasks]);

  async function handleAdd(data: TaskCreateData) {
    try {
      setError(null);
      await createTask(data);
      await loadTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to add task");
    }
  }

  async function handleUpdate(id: number, data: TaskUpdateData) {
    try {
      setError(null);
      await updateTask(id, data);
      setEditingTask(null);
      await loadTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to update task");
    }
  }

  async function handleToggle(id: number) {
    try {
      setError(null);
      await toggleTask(id);
      await loadTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to toggle task");
    }
  }

  async function handleDelete(id: number) {
    try {
      setError(null);
      await deleteTask(id);
      await loadTasks();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to delete task");
    }
  }

  // Collect all unique tags from tasks for the filter dropdown
  const allTags = Array.from(new Set(tasks.flatMap((t) => t.tags || [])));

  return (
    <div className="max-w-3xl mx-auto py-8 px-4">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Evolution of Todo</h1>

      {/* Error banner */}
      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md mb-4 text-sm">
          {error}
        </div>
      )}

      {/* Add/Edit form */}
      <div className="mb-6">
        <TaskForm
          onAdd={handleAdd}
          onUpdate={handleUpdate}
          editingTask={editingTask}
          onCancelEdit={() => setEditingTask(null)}
        />
      </div>

      {/* Filter bar */}
      <div className="mb-4">
        <FilterBar filters={filters} onFiltersChange={setFilters} availableTags={allTags} />
      </div>

      {/* Task list */}
      {loading ? (
        <div className="text-center py-12 text-gray-500">
          <p>Loading tasks...</p>
        </div>
      ) : (
        <TaskList
          tasks={tasks}
          onToggle={handleToggle}
          onEdit={setEditingTask}
          onDelete={handleDelete}
        />
      )}
    </div>
  );
}
