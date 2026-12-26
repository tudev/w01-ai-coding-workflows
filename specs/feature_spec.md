# Part 2 Micro-Spec — Make It Yours

Pick **ONE** feature idea below (or invent your own), then fill in the **5-line micro-spec** inside the `STUDENT EDIT ZONE`.

### Feature Ideas
- **Option A — Course Filter:** `filter_by_course(tasks, course_code)` returns only tasks matching a course code like `"CIS 2168"` (case-insensitive, ignoring extra spaces).
- **Option B — Urgent Flag:** `get_urgent_tasks(tasks, today)` returns unfinished tasks due within 48 hours (`0 <= days_until_due <= 2`).
- **Option C — Study Hours:** `total_study_hours(tasks, course=None)` sums estimated `"hours"` for unfinished tasks (all courses or one specific course).

---

<!-- ====================================================================== -->
<!-- 👋 STUDENT EDIT ZONE — Part 2: Fill In Your 5-Line Micro-Spec          -->
<!-- ====================================================================== -->

- **Feature Name:** `filter_by_course`
- **Goal:** Return tasks belonging to a specific Temple course code.
- **Inputs:** `tasks: list[dict]`, `course_code: str`
- **Output:** New `list[dict]` matching `course_code` (case-insensitive, whitespace stripped).
- **Edge Case:** Return `[]` if no match or empty list; do NOT mutate the input list.

<!-- ====================================================================== -->
<!-- END STUDENT EDIT ZONE                                                  -->
<!-- ====================================================================== -->
