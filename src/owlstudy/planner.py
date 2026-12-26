"""Core study-task planning logic for owlstudy.

Part 1 Goal: Fix the 3 bugs below so `pytest` reports 5 passed (without editing
`tests/test_planner.py`).
"""

from __future__ import annotations

from datetime import date


def format_priority_label(priority: int) -> str:
    """Convert a numeric priority (1=highest, 3=lowest) to a short label."""
    labels = {1: "HIGH", 2: "MED", 3: "LOW"}
    return labels.get(priority, "LOW")


def days_until_due(task: dict, today: date) -> int:
    """Return whole days from `today` until the task's `due_date`."""
    return (task["due_date"] - today).days


def sort_tasks(tasks: list[dict]) -> list[dict]:
    """Return a NEW list sorted by priority (1 first), breaking ties by earliest due_date."""
    return sorted(tasks, key=lambda task: (task["priority"], task["due_date"]))


def is_overdue(task: dict, today: date) -> bool:
    """Return True only if the task is unfinished and its due_date is strictly before today."""
    if task.get("done", False):
        return False
    return task["due_date"] < today


def dedupe_tasks(tasks: list[dict]) -> list[dict]:
    """Remove duplicate tasks matching (course, title) case-insensitively, keeping first seen."""
    seen: set[tuple[str, str]] = set()
    unique: list[dict] = []
    for task in tasks:
        key = (task["course"].strip().upper(), task["title"].strip().lower())
        if key not in seen:
            seen.add(key)
            unique.append(task)
    return unique


# ============================================================================
# 👋 STUDENT EDIT ZONE — Part 2: Add Your Custom Feature Below!
# Implement the feature you specified in `specs/feature_spec.md` and tested
# in `tests/test_custom.py`. Keep functions pure and easy to read.
# ============================================================================


def filter_by_course(tasks: list[dict], course_code: str) -> list[dict]:
    """Return a new list of tasks matching `course_code` (case-insensitive, stripped)."""
    target = course_code.strip().upper()
    return [task for task in tasks if task.get("course", "").strip().upper() == target]
