"""Part 2 acceptance tests — Option A (filter_by_course)."""

from owlstudy.planner import filter_by_course


def test_filter_by_course_case_insensitive():
    tasks = [
        {"course": "CIS 2168", "title": "Lab 4"},
        {"course": "MATH 1042", "title": "Set 3"},
        {"course": " cis 2168 ", "title": "Quiz 2"},
    ]
    snapshot = list(tasks)

    result = filter_by_course(tasks, " cis 2168 ")

    assert [t["title"] for t in result] == ["Lab 4", "Quiz 2"]
    assert tasks == snapshot


def test_filter_by_course_no_match_or_empty():
    assert filter_by_course([{"course": "CIS 2168", "title": "Lab 4"}], "CIS 3207") == []
    assert filter_by_course([], "CIS 2168") == []
