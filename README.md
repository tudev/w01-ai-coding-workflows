# TUDev W01 — AI Coding Workflows Done Right

> **Spring 2027 Series:** Building with AI Agents & Assistants (Workshop 1 of 6)  
> **One Concrete Outcome:** Leave able to steer an AI coding assistant using repo rules (`AGENTS.md`), a short feature spec, and automated `pytest` verification to ship clean Python code you actually understand.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/tudev/w01-ai-coding-workflows)

**Zero Local Install • Zero Credit Card • Zero API Keys Required**

---

## Step 0 — Copy & Launch in GitHub Codespaces (2 minutes)

1. Click the green **`Use this template`** button (top right of this GitHub page) → **`Create a new repository`** on your own GitHub account.
2. In **your new repository**, click the green **`<> Code`** button → **`Codespaces`** tab → **`Create codespace on main`**.
3. Wait ~30–45 seconds for VS Code Web and the Python 3.12 environment to finish loading.

*(Just testing quickly without making a copy? Click the **Open in GitHub Codespaces** badge above!)*

---

## Part 1 — The Core Win (≤ 20 min): Go from 3 Failing Tests to All Green

> *"If you finish Part 1, you've already done the most important thing tonight."*

### 1. See the Starting Bugs
Open the Codespaces terminal (**`Ctrl + \``** or **View → Terminal**) and run:

```bash
pytest
```

You should see **`3 failed, 2 passed`**:
- `test_priority_tiebreaker` — bad sort order / mutates input
- `test_overdue_boundary` — marks today's homework as overdue
- `test_dedupe_tasks` — crashes with `TypeError: unhashable type: 'dict'`

### 2. Add Your Repo Rules (`AGENTS.md`)
Open **`AGENTS.md`**, find the **`STUDENT EDIT ZONE`**, and replace the placeholders with crisp, concrete rules:

```markdown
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
- Summarize every changed line in plain English.
```

### 3. Fix with AI + Verify
Open **GitHub Copilot Chat** in the left sidebar (or paste `AGENTS.md` + `planner.py` + `pytest` output into free Gemini/ChatGPT) and send:

> *"Follow `@AGENTS.md` strictly. Run `pytest` (or inspect `tests/test_planner.py`), identify the 3 bugs in `src/owlstudy/planner.py`, and fix ONLY `planner.py` without changing any existing tests. After editing, run `pytest` and explain each fix in one sentence."*

Now verify both commands in your terminal:

```bash
pytest
python -m owlstudy.cli demo
```

### ✅ Checkpoint 1
Once you see **`5 passed`** and the formatted Temple study schedule in your terminal, **turn and show your neighbor!**

---

## Part 2 — Make It Yours (25 min): Spec → Red → Green → Diff

Now build a brand-new feature **you** choose — defining "done" *before* the AI writes a single line of code.

1. **Write a 5-line micro-spec:** Open `specs/feature_spec.md`, pick **Option A** (Course Filter), **Option B** (Urgent Flag), or **Option C** (Study Hours) — or invent your own — and fill in the `STUDENT EDIT ZONE`.
2. **Write 2 tests FIRST (Red):** Open `tests/test_custom.py`, add 1 happy-path test + 1 edge-case test, and run `pytest`. Confirm your 2 new tests **FAIL** before prompting AI!
3. **Steer AI with context:**
   > *"Implement `@specs/feature_spec.md` inside the `STUDENT EDIT ZONE` of `src/owlstudy/planner.py`, following `@AGENTS.md`, until all tests in `pytest` pass."*
4. **Verify & inspect:**
   ```bash
   pytest
   git diff
   ```

### ✅ Checkpoint 2
All **7 tests GREEN** (`5 core + 2 custom`) and you can explain every line in `git diff`!

### What Just Happened?
```text
Human Spec + Failing Test (Red)
        │
        ▼
Repo Rules (AGENTS.md) ──► Scoped AI Draft ──► Auto Verify (pytest) ──► Human Diff Audit ──► Commit
                                 ▲                      │
                                 └─── if RED, feed ─────┘
                                     exact error back
```

---

## Part 3 — Diff Auditing & Extension Challenges (25 min)

### The 3-Question Diff Audit (Run Before Every Commit)
1. **Scope Check:** Did the AI only touch files in my spec — and leave existing tests intact?
2. **Edge-Case Check:** What happens on empty lists `[]`, `None`, boundary dates, or mutating caller inputs?
3. **30-Second Ownership Test:** Can I explain every changed line out loud in 30 seconds? *(If not, ask AI to simplify it first!)*

### Self-Paced Extension Challenges
- **Extension 1 — Add a Lint Gate (`ruff`):** Add *"Run `ruff check .` with 0 errors"* to `AGENTS.md`. Leave an unused import in `planner.py` and verify the AI catches and removes it automatically.
- **Extension 2 — Reusable Diff-Review Prompt:** Create `prompts/diff-review.md` encoding the 3-Question Diff Audit and run it against your Part 2 feature.
- **Extension 3 — Bootstrap Your Own Repo:** Draft a 15-line `AGENTS.md` for one of your own class, hackathon, or portfolio repos — bring it to next week's **TUDev Weekly Casual Hangout**!

---

## Quick Troubleshooting FAQ

| Gotcha | Instant Fix |
| :--- | :--- |
| **Codespaces takes > 60s to boot** | Wait for the terminal prompt. If stuck > 90s, refresh the browser tab once, or run locally (`python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"`). |
| **Copilot Chat asks to sign in or stalls** | Click **Sign in with GitHub** in the left sidebar (Copilot Free is included with GitHub). Fallback: paste `AGENTS.md` + `planner.py` + `pytest` output into free Gemini or ChatGPT in another tab. |
| **`pytest: command not found`** | Run `python -m pytest` or `uv run pytest`. |
| **AI edited `tests/test_planner.py`!** | Run `git checkout -- tests/test_planner.py` to restore the original tests, confirm the guardrail is in `AGENTS.md`, and re-prompt. |
| **AI rewrote the whole file or broke everything** | Reset cleanly with `git checkout -- src/owlstudy/planner.py` and ask AI to fix one failing test at a time. |

---

## Safety Checkpoint Branches (Presenter & Self-Study Reference)
- `main` / `checkpoint-0-starter` — Clean starting state (`3 failed, 2 passed`)
- `checkpoint-1-green` — Completed `AGENTS.md` + all 3 bugs fixed (`5 passed`)
- `checkpoint-2-feature` — Example Part 2 micro-spec + 2 custom tests + `filter_by_course` (`7 passed`)
- `checkpoint-3-extensions` — Added `ruff check .` gate + `prompts/diff-review.md` (`7 passed`, 0 lint issues)
