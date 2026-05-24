# RECOVER FROM EMPTY DIFF PROMPT

Use when an **implementation phase finished with no file changes**.

Typical symptoms:

- agent wrote a plan but edited nothing,
- `git diff` is empty after "implementation",
- agent tried to start the next phase without a commit,
- agent summarized a phase as complete with no local commit.

Do not continue to the next phase. Do not batch fixes across phases.

Do not push, fetch, pull, create PRs, or create tags.

## Step 1 — Diagnose (run first)

```bash
pwd
git status --short
git log --oneline -5
find . -maxdepth 3 -type f | sort | head -100
```

Report:

- confirmed repository root (must be `code-veil-analyzer` project root),
- current branch,
- last 5 commits,
- whether `src/`, `tests/`, `pyproject.toml` exist,
- which phase was attempted,
- why no files changed (wrong directory, plan-only, skipped edits, etc.).

## Step 2 — Identify next unfinished phase

Open `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.

Cross-check:

- `git log --oneline` against expected phase commit messages,
- `context/foundation/roadmap.md` if present,
- on-disk files vs phase deliverables.

Execute **only the next unfinished phase**. Do not replay completed phases.

## Step 3 — Start phase correctly

Write:

```text
Using skills: <from phase section>
```

Read every skill file for that phase from `.ai/skills/<skill-name>/README.md`.

## Step 4 — Implement (required)

Edit **real repository files** for this phase only.

If you cannot identify files to change, stop and report what is missing from the pack.

Planning without edits is not recovery. You must modify files.

## Step 5 — Run mise checks

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
# when src/ exists:
mise exec -- mypy src
```

Skip only checks not applicable yet; document why.

If checks fail, stop and fix. Do not commit broken state.

## Step 6 — Show diff

```bash
git status --short
git diff --stat
git diff --name-only
```

If diff is still empty, stop. Do not commit. Report blocker.

## Step 7 — Create one local commit

Use `.ai/skills/commit-strategy/README.md`.

```bash
git add <relevant files only>
git commit -m "<phase commit message from MASTER prompt>"
git log --oneline -1
git status --short
```

Verify HEAD shows the expected commit message.

If commit fails or verification fails, stop.

## Step 8 — Stop

Do **not** start the next phase in this run.

Return:

- root cause of empty diff,
- phase recovered,
- files changed,
- commit hash and message,
- check results,
- instruction to resume with `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` or `prompts/CURSOR_RESUME_PROMPT.md`.

## Rules reminder

- all Python/test/lint/type commands through `mise exec --` or `mise run <task>`,
- empty git diff during implementation = failed phase,
- commit verification is part of the phase, not optional cleanup,
- do not summarize recovery as complete unless the local commit exists.
