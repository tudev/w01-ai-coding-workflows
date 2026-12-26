"""Core verification suite for owlstudy (DO NOT MODIFY these tests in Part 1)."""

from datetime import date

from owlstudy.planner import (
    days_until_due,
    dedupe_tasks,
    format_priority_label,
    is_overdue,
    sort_tasks,
)


def test_format_priority_label():
    assert format_priority_label(1) == "HIGH"
    assert format_priority_label(2) == "MED"
    assert format_priority_label(3) == "LOW"


def test_days_until_due():
    today = date(2027, 1, 20)
    task = {"title": "Lab 4", "due_date": date(2027, 1, 23)}
    assert days_until_due(task, today) == 3


def test_priority_tiebreaker():
    """High priority comes first; ties break by earliest due_date; input must not mutate."""
    original = [
        {"course": "CIS 3207", "title": "Quiz Prep", "priority": 1, "due_date": date(2027, 1, 22)},
        {"course": "MATH 1042", "title": "Set 3", "priority": 2, "due_date": date(2027, 1, 21)},
        {"course": "CIS 2168", "title": "Lab 4", "priority": 1, "due_date": date(2027, 1, 20)},
    ]
    snapshot = list(original)

    ordered = sort_tasks(original)

    assert [t["title"] for t in ordered] == ["Lab 4", "Quiz Prep", "Set 3"]
    assert original == snapshot, "sort_tasks must return a new list without mutating input"


def test_overdue_boundary():
    """A task due today is NOT overdue; only strictly past unfinished tasks are overdue."""
    today = date(2027, 1, 20)
    due_yesterday = {"title": "Reading", "due_date": date(2027, 1, 19), "done": False}
    due_today = {"title": "Lab 4", "due_date": date(2027, 1, 20), "done": False}
    done_yesterday = {"title": "Setup", "due_date": date(2027, 1, 19), "done": True}

    assert is_overdue(due_yesterday, today) is True
    assert is_overdue(due_today, today) is False
    assert is_overdue(done_yesterday, today) is False


def test_dedupe_tasks():
    """Duplicate (course, title) tasks collapse case-insensitively while preserving order."""
    tasks = [
        {"course": "CIS 2168", "title": "Lab 4", "priority": 1},
        {"course": " cis 2168 ", "title": "lab 4", "priority": 2},
        {"course": "CIS 3207", "title": "Quiz Prep", "priority": 1},
    ]

    result = dedupe_tasks(tasks)

    assert len(result) == 2
    assert result[0]["course"] == "CIS 2168"
    assert result[0]["priority"] == 1
    assert result[1]["course"] == "CIS 3207"
