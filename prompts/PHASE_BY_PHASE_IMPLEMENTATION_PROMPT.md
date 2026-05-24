# PHASE-BY-PHASE IMPLEMENTATION PROMPT — Code Veil Analyzer

**Recommended entry point for building the full MVP.**

This prompt orchestrates incremental generation. Phase definitions, skills, files, and commit messages live in `prompts/MASTER_IMPLEMENTATION_PROMPT.md`. This file adds strict execution rules so work does not collapse into one huge no-commit run.

Do not push, fetch, pull, create PRs, or create tags.

## Before you start

1. Run `prompts/VERIFY_PACK_READY_PROMPT.md` (read-only). If any check fails, stop and report gaps. Do not implement.
2. Read `AGENTS.md`, `.cursor/rules/phase-gates.mdc`, `.cursor/rules/workflow.mdc`, `.cursor/rules/environment.mdc`.
3. Read `prompts/MASTER_IMPLEMENTATION_PROMPT.md` in full once.

## Orchestration model

Execute **Phases 1–15 sequentially**, one phase at a time.

```text
Phase N → implement → mise checks → phase gate → local commit → verify commit → Phase N+1
```

Rules:

- complete exactly **one phase** before starting the next,
- never batch multiple implementation phases in one turn,
- never skip a phase gate,
- never skip commit verification,
- if any gate fails, stop immediately (use recovery prompts below).

The repository evolution is part of the deliverable.

The task is **not successful** unless `git log --oneline` shows **multiple local commits** corresponding to implementation phases (typically phases 2–14).

Commit verification is part of the phase, not an optional cleanup step.

The agent must not summarize a phase as complete unless the local commit exists.

## Per-phase loop (mandatory)

For each phase in `MASTER_IMPLEMENTATION_PROMPT.md`:

### 1. Start

Write:

```text
Using skills: <from phase section>
```

Read every skill file listed for that phase. Do not code until done.

### 2. Implement

Edit **real repository files** for the current phase only.

Implementation phases (2–14) must produce a non-empty diff.

If you only wrote a plan and did not edit files, the phase failed. Stop.

### 3. Run mise checks

All commands through mise:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
# when src/ exists:
mise exec -- mypy src
```

Or: `mise run check` (when applicable).

Skip only checks that do not apply yet; document why.

**Failed checks mean stop.** Do not continue.

### 4. Phase gate (before commit)

```bash
git status --short
git diff --stat
git diff --name-only
```

Verify changed files match the current phase. Do not stage unrelated files.

**Empty git diff during an implementation phase means stop.** Do not continue.

Use `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md` if this happens.

### 5. Commit

Use `.ai/skills/commit-strategy/README.md`.

```bash
git add <relevant files only>
git commit -m "<phase commit message from MASTER prompt>"
```

**Failed commit means stop.** Do not continue.

### 6. Verify commit

```bash
git log --oneline -1
git status --short
```

Confirm the expected commit message appears at HEAD.

If `git log --oneline -1` does not show the expected commit, stop.

If the working tree contains unexpected unstaged files, stop and report.

### 7. Phase summary

Report for this phase only:

- skills used (with paths),
- commit hash and message,
- files changed,
- check results,
- whether the next phase may start.

### 8. Continue

Only after steps 3–6 pass, start the next phase.

Read-only phases (1 and 15) may skip commit when diff is empty.

## Hard stops (never continue)

| Condition | Action |
|---|---|
| empty `git diff` in implementation phase | stop → `RECOVER_FROM_EMPTY_DIFF_PROMPT.md` |
| checks failed | stop and fix current phase |
| commit failed | stop and fix current phase |
| commit verification failed | stop and fix current phase |
| only planning, no file edits | stop → recovery prompt |
| multiple phases without commit | stop; redo last incomplete phase |

## Environment

Forbidden: plain `python`, `pip`, `pytest`, `ruff`, `mypy`, system Python.

Allowed:

```bash
mise exec -- python ...
mise exec -- python -m pip ...
mise exec -- pytest ...
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil ...
mise run <task>
```

## Phase map (execute in order)

| Phase | Type | Commit expected |
|---|---|---|
| 1 — Inspect repo | read-only | no |
| 2 — Bootstrap package | implementation | yes |
| 3 — CLI skeleton | implementation | yes |
| 4 — Scanner | implementation | yes |
| 5 — Analysis model | implementation | yes |
| 6 — Heuristics | implementation | yes |
| 7 — Scoring | implementation | yes |
| 8 — Renderers | implementation | yes |
| 9 — Schema validation | implementation | yes |
| 10 — Tests and fixtures | implementation | yes |
| 11 — OpenAI adapter | implementation | yes |
| 12 — OpenAI validation | implementation | yes |
| 13 — README | implementation | yes |
| 14 — Final checks | implementation | yes (if fixes) |
| 15 — Summary | read-only | no |

Full details for each phase: `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.

## Recovery and resume

| Situation | Prompt |
|---|---|
| empty diff / no files changed | `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md` |
| interrupted mid-MVP | re-paste this file; inspect `git log`, continue next unfinished phase in `MASTER` |
| pre-flight pack check | `prompts/VERIFY_PACK_READY_PROMPT.md` |

Do not use removed prompts (`ONE_SHOT`, `START_IMPLEMENTATION`, `EXECUTE_PHASE`, `CURSOR_RESUME`).

## After Phase 15

Run quality bar checks from `context/foundation/quality-bar.md`.

Then run `prompts/FINAL_SELF_REVIEW_PROMPT.md` (read-only; no code changes).

Optional: `prompts/LINKEDIN_POST_GENERATION_PROMPT.md`.

## Success criteria

- MVP works per `MASTER_IMPLEMENTATION_PROMPT.md`,
- `git log --oneline` shows multiple phase commits (not one mega commit),
- all mise checks pass,
- no push/fetch/pull/PR/tag actions taken,
- self-review run separately after implementation.

## Final response

Include:

- skills used per phase (names and paths),
- every commit created (hash + message),
- files created/changed,
- commands run,
- test/lint/type results,
- known limitations,
- manual verification commands,
- reminder: do not push.
