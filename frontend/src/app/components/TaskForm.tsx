"use client";

import { useState, useEffect } from "react";
import { Task, TaskCreateData, TaskUpdateData } from "../lib/api";

interface TaskFormProps {
  onAdd: (data: TaskCreateData) => void;
  onUpdate: (id: number, data: TaskUpdateData) => void;
  editingTask: Task | null;
  onCancelEdit: () => void;
}

export default function TaskForm({ onAdd, onUpdate, editingTask, onCancelEdit }: TaskFormProps) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] = useState("medium");
  const [tagsInput, setTagsInput] = useState("");
  const [dueDate, setDueDate] = useState("");

  useEffect(() => {
    if (editingTask) {
      setTitle(editingTask.title);
      setDescription(editingTask.description || "");
      setPriority(editingTask.priority);
      setTagsInput(editingTask.tags ? editingTask.tags.join(", ") : "");
      setDueDate(editingTask.due_date || "");
    } else {
      resetForm();
    }
  }, [editingTask]);

  function resetForm() {
    setTitle("");
    setDescription("");
    setPriority("medium");
    setTagsInput("");
    setDueDate("");
  }

  function parseTags(input: string): string[] {
    return input
      .split(",")
      .map((t) => t.trim())
      .filter((t) => t.length > 0);
  }

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!title.trim()) return;

    const tags = parseTags(tagsInput);
    const due = dueDate || null;

    if (editingTask) {
      onUpdate(editingTask.id, { title, description, priority, tags, due_date: due });
    } else {
      onAdd({ title, description, priority, tags, due_date: due });
    }
    resetForm();
  }

  return (
    <form onSubmit={handleSubmit} className="bg-white border border-gray-300 rounded-lg p-4 space-y-3">
      <h2 className="font-semibold text-gray-800">
        {editingTask ? "Edit Task" : "Add New Task"}
      </h2>

      {/* Title */}
      <input
        type="text"
        placeholder="Task title *"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        required
        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
      />

      {/* Description */}
      <input
        type="text"
        placeholder="Description (optional)"
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
      />

      {/* Priority + Tags + Due date row */}
      <div className="flex flex-wrap gap-3">
        {/* Priority */}
        <select
          value={priority}
          onChange={(e) => setPriority(e.target.value)}
          className="px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
        >
          <option value="high">High Priority</option>
          <option value="medium">Medium Priority</option>
          <option value="low">Low Priority</option>
        </select>

        {/* Tags */}
        <input
          type="text"
          placeholder="Tags (comma-separated)"
          value={tagsInput}
          onChange={(e) => setTagsInput(e.target.value)}
          className="flex-1 min-w-[150px] px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
        />

        {/* Due date */}
        <input
          type="date"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
          className="px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
        />
      </div>

      {/* Buttons */}
      <div className="flex gap-2">
        <button
          type="submit"
          className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 text-sm font-medium"
        >
          {editingTask ? "Save Changes" : "Add Task"}
        </button>
        {editingTask && (
          <button
            type="button"
            onClick={() => {
              onCancelEdit();
              resetForm();
            }}
            className="px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300 text-sm"
          >
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}
