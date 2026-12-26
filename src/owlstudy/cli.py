"""Minimal CLI demo for owlstudy (`python -m owlstudy.cli demo`)."""

from __future__ import annotations

import sys
from datetime import date, timedelta

from owlstudy.planner import (
    days_until_due,
    dedupe_tasks,
    format_priority_label,
    is_overdue,
    sort_tasks,
)


def sample_tasks(today: date) -> list[dict]:
    """Sample Temple coursework tasks (includes one intentional duplicate)."""
    return [
        {
            "course": "MATH 1042",
            "title": "Calc II Set 3",
            "priority": 2,
            "due_date": today + timedelta(days=4),
            "hours": 2.5,
            "done": False,
        },
        {
            "course": "CIS 3207",
            "title": "Quiz Prep",
            "priority": 1,
            "due_date": today + timedelta(days=1),
            "hours": 1.5,
            "done": False,
        },
        {
            "course": "CIS 2168",
            "title": "Lab 4",
            "priority": 1,
            "due_date": today,
            "hours": 3.0,
            "done": False,
        },
        {
            "course": "cis 2168",
            "title": "lab 4",
            "priority": 1,
            "due_date": today,
            "hours": 3.0,
            "done": False,
        },
    ]


def format_due_text(days: int) -> str:
    if days < 0:
        return f"OVERDUE ({abs(days)}d ago)"
    if days == 0:
        return "Today (0d)"
    if days == 1:
        return "Tomorrow (1d)"
    return f"In {days} days"


def run_demo() -> None:
    today = date.today()
    cleaned = sort_tasks(dedupe_tasks(sample_tasks(today)))

    print("\nOwlStudy — Upcoming Temple Study Schedule")
    print("-" * 52)
    for task in cleaned:
        label = format_priority_label(task["priority"])
        days = days_until_due(task, today)
        status = "OVERDUE!" if is_overdue(task, today) else format_due_text(days)
        name = f"{task['course']} {task['title']}"
        print(f"  [{label:<4}] {name:<24} Due: {status}")
    print()


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args or args[0] == "demo":
        run_demo()
        return 0
    print("Usage: python -m owlstudy.cli demo")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
