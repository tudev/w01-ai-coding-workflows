"""Part 2 acceptance tests — write 2 tests FIRST (Red), then steer AI to make them Green!"""

# ============================================================================
# 👋 STUDENT EDIT ZONE — Part 2: Add Your 2 Custom Acceptance Tests Below!
#
# Tip: Write 1 expected-path test + 1 edge-case test BEFORE asking AI to edit
# `src/owlstudy/planner.py`, then run `pytest` to confirm both new tests FAIL.
#
# Example (Option A — Course Filter):
#
# from owlstudy.planner import filter_by_course
#
# def test_filter_by_course_case_insensitive():
#     tasks = [
#         {"course": "CIS 2168", "title": "Lab 4"},
#         {"course": "MATH 1042", "title": "Set 3"},
#     ]
#     result = filter_by_course(tasks, " cis 2168 ")
#     assert [t["title"] for t in result] == ["Lab 4"]
#
# def test_filter_by_course_no_match():
#     assert filter_by_course([{"course": "CIS 2168", "title": "Lab 4"}], "CIS 3207") == []
# ============================================================================
