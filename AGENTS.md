# AGENTS.md — owlstudy (TUDev Workshop 1)

> This file gives AI coding assistants (GitHub Copilot, Antigravity, Cursor, Gemini CLI, Claude) clear project context, hard guardrails, and how to verify their work.

<!-- ====================================================================== -->
<!-- 👋 STUDENT EDIT ZONE — Part 1: Add Your Project Rules Below!           -->
<!-- Paste or write:                                                        -->
<!--   1. Stack & Commands (Python 3.12 stdlib only, run `pytest`)          -->
<!--   2. Architecture (where core logic vs. CLI lives)                     -->
<!--   3. Hard Guardrails (NEVER modify tests/test_planner.py, pure funcs)  -->
<!--   4. Definition of Done (run pytest, 0 failures, summarize diff)       -->
<!-- ====================================================================== -->

## Stack & Commands
- Python 3.12 standard library only. Do NOT add third-party packages.
- Verification command: `pytest`

## Architecture
- Core logic lives in `src/owlstudy/planner.py`.
- Terminal output lives in `src/owlstudy/cli.py`.

## Hard Guardrails
- NEVER modify `tests/test_planner.py` to make tests pass.
- Keep functions pure: do not mutate caller lists/dicts in place.
- Keep edits small, readable, and scoped strictly to the task.

## Definition of Done
- Run `pytest` and confirm all tests pass (0 failures).
- Run `ruff check .` and confirm 0 lint errors.
- Summarize every changed line in plain English.

<!-- ====================================================================== -->
<!-- END STUDENT EDIT ZONE                                                  -->
<!-- ====================================================================== -->
