"use client";

import { Task } from "../lib/api";

interface TaskListProps {
  tasks: Task[];
  onToggle: (id: number) => void;
  onEdit: (task: Task) => void;
  onDelete: (id: number) => void;
}

const priorityColors: Record<string, string> = {
  high: "bg-red-100 text-red-800 border-red-300",
  medium: "bg-amber-100 text-amber-800 border-amber-300",
  low: "bg-green-100 text-green-800 border-green-300",
};

const priorityDots: Record<string, string> = {
  high: "bg-red-500",
  medium: "bg-amber-500",
  low: "bg-green-500",
};

function isOverdue(task: Task): boolean {
  if (!task.due_date || task.status === "complete") return false;
  return new Date(task.due_date) < new Date(new Date().toISOString().split("T")[0]);
}

function formatDate(dateStr: string): string {
  const date = new Date(dateStr + "T00:00:00");
  return date.toLocaleDateString("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
  });
}

export default function TaskList({ tasks, onToggle, onEdit, onDelete }: TaskListProps) {
  if (tasks.length === 0) {
    return (
      <div className="text-center py-12 text-gray-500">
        <p className="text-lg">No tasks yet</p>
        <p className="text-sm mt-1">Add a task using the form above</p>
      </div>
    );
  }

  return (
    <ul className="space-y-3">
      {tasks.map((task) => (
        <li
          key={task.id}
          className={`border rounded-lg p-4 transition-colors ${
            task.status === "complete"
              ? "bg-gray-50 border-gray-200"
              : "bg-white border-gray-300"
          }`}
        >
          <div className="flex items-start gap-3">
            {/* Toggle checkbox */}
            <button
              onClick={() => onToggle(task.id)}
              className={`mt-1 w-5 h-5 rounded border-2 flex items-center justify-center flex-shrink-0 ${
                task.status === "complete"
                  ? "bg-blue-500 border-blue-500 text-white"
                  : "border-gray-400 hover:border-blue-400"
              }`}
              title={task.status === "complete" ? "Mark incomplete" : "Mark complete"}
            >
              {task.status === "complete" && (
                <svg className="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                </svg>
              )}
            </button>

            {/* Task content */}
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2">
                {/* Priority dot */}
                <span
                  className={`w-2.5 h-2.5 rounded-full flex-shrink-0 ${priorityDots[task.priority] || priorityDots.medium}`}
                  title={`${task.priority} priority`}
                />
                {/* Title */}
                <h3
                  className={`font-medium truncate ${
                    task.status === "complete"
                      ? "line-through text-gray-400"
                      : "text-gray-900"
                  }`}
                >
                  {task.title}
                </h3>
              </div>

              {/* Description */}
              {task.description && (
                <p
                  className={`text-sm mt-1 ${
                    task.status === "complete" ? "line-through text-gray-300" : "text-gray-600"
                  }`}
                >
                  {task.description}
                </p>
              )}

              {/* Tags + Due date row */}
              <div className="flex flex-wrap items-center gap-2 mt-2">
                {/* Priority badge */}
                <span
                  className={`text-xs px-2 py-0.5 rounded-full border ${priorityColors[task.priority] || priorityColors.medium}`}
                >
                  {task.priority}
                </span>

                {/* Tag badges */}
                {task.tags &&
                  task.tags.map((tag, i) => (
                    <span
                      key={i}
                      className="text-xs px-2 py-0.5 rounded-full bg-blue-100 text-blue-700 border border-blue-200"
                    >
                      {tag}
                    </span>
                  ))}

                {/* Due date */}
                {task.due_date ? (
                  <span
                    className={`text-xs ${
                      isOverdue(task)
                        ? "text-red-600 font-semibold"
                        : "text-gray-500"
                    }`}
                  >
                    {isOverdue(task) ? "Overdue: " : "Due: "}
                    {formatDate(task.due_date)}
                  </span>
                ) : (
                  <span className="text-xs text-gray-400">No due date</span>
                )}
              </div>
            </div>

            {/* Action buttons */}
            <div className="flex gap-1 flex-shrink-0">
              <button
                onClick={() => onEdit(task)}
                className="px-2 py-1 text-sm text-blue-600 hover:bg-blue-50 rounded"
                title="Edit task"
              >
                Edit
              </button>
              <button
                onClick={() => onDelete(task.id)}
                className="px-2 py-1 text-sm text-red-600 hover:bg-red-50 rounded"
                title="Delete task"
              >
                Delete
              </button>
            </div>
          </div>
        </li>
      ))}
    </ul>
  );
}
