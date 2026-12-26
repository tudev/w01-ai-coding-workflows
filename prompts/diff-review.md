# Reusable Diff-Review Prompt (3-Question Diff Audit)

Review the current `git diff` against `AGENTS.md` and `specs/feature_spec.md` using these three checks:

1. **Scope Check:**
   - List every modified file. Flag any edit outside the requested feature/spec, any edits to `tests/test_planner.py`, or any new third-party dependencies.
2. **Edge-Case Check:**
   - Check for unhandled empty lists (`[]`), `None`/missing dictionary keys, off-by-one boundary dates (`today` vs. overdue), or accidental in-place mutation of caller inputs (`list.sort()` instead of `sorted()`).
3. **30-Second Ownership Check:**
   - Explain each changed function in 1–2 plain sentences. If any block is unnecessarily clever or hard to read, propose a simpler alternative.

Finish with a clear **PASS** or **NEEDS FIXES** verdict and concrete next steps.
