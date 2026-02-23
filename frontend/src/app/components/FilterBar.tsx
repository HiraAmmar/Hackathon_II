"use client";

import { FetchTasksParams } from "../lib/api";

interface FilterBarProps {
  filters: FetchTasksParams;
  onFiltersChange: (filters: FetchTasksParams) => void;
  availableTags: string[];
}

export default function FilterBar({ filters, onFiltersChange, availableTags }: FilterBarProps) {
  const hasFilters =
    filters.search || filters.status || filters.priority || filters.tag || filters.sort_by;

  return (
    <div className="bg-white border border-gray-300 rounded-lg p-4 space-y-3">
      {/* Search */}
      <input
        type="text"
        placeholder="Search tasks by keyword..."
        value={filters.search || ""}
        onChange={(e) => onFiltersChange({ ...filters, search: e.target.value || undefined })}
        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm"
      />

      {/* Filters row */}
      <div className="flex flex-wrap gap-3">
        {/* Status filter */}
        <select
          value={filters.status || ""}
          onChange={(e) => onFiltersChange({ ...filters, status: e.target.value || undefined })}
          className="px-3 py-2 border border-gray-300 rounded-md text-sm"
        >
          <option value="">All Statuses</option>
          <option value="incomplete">Incomplete</option>
          <option value="complete">Complete</option>
        </select>

        {/* Priority filter */}
        <select
          value={filters.priority || ""}
          onChange={(e) => onFiltersChange({ ...filters, priority: e.target.value || undefined })}
          className="px-3 py-2 border border-gray-300 rounded-md text-sm"
        >
          <option value="">All Priorities</option>
          <option value="high">High</option>
          <option value="medium">Medium</option>
          <option value="low">Low</option>
        </select>

        {/* Tag filter */}
        <select
          value={filters.tag || ""}
          onChange={(e) => onFiltersChange({ ...filters, tag: e.target.value || undefined })}
          className="px-3 py-2 border border-gray-300 rounded-md text-sm"
        >
          <option value="">All Tags</option>
          {availableTags.map((tag) => (
            <option key={tag} value={tag}>
              {tag}
            </option>
          ))}
        </select>

        {/* Sort */}
        <select
          value={filters.sort_by || ""}
          onChange={(e) => onFiltersChange({ ...filters, sort_by: e.target.value || undefined })}
          className="px-3 py-2 border border-gray-300 rounded-md text-sm"
        >
          <option value="">Sort by: Created (newest)</option>
          <option value="due_date">Sort by: Due Date</option>
          <option value="priority">Sort by: Priority</option>
          <option value="title">Sort by: Title (A-Z)</option>
        </select>

        {/* Clear filters */}
        {hasFilters && (
          <button
            onClick={() => onFiltersChange({})}
            className="px-3 py-2 text-sm text-red-600 hover:bg-red-50 rounded-md border border-red-200"
          >
            Clear Filters
          </button>
        )}
      </div>
    </div>
  );
}
