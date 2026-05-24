# CURSOR RESUME PROMPT

Continue implementing Code Veil Analyzer.

## Inspect first

```bash
git status
git log --oneline --decorate -15
```

Inspect project state. Do not assume what is already done.

## Continue from

Find the next unfinished phase in `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.
Follow orchestration rules in `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md`.
Cross-check `context/foundation/roadmap.md`.

## Rules

Before continuing, read:

- `AGENTS.md`
- `.cursor/rules/skill-routing.mdc`

At the start of the resumed phase, write:

```text
Using skills: <from master prompt phase>
```

Remember:

- use mise for every Python/test/lint/type command,
- keep commits local; do not push,
- run checks before committing:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
```

- commit after meaningful milestones,
- keep deterministic core as source of truth,
- canonical schemas: `schemas/analysis-report.schema.json`, `schemas/openai-response.schema.json`.

## If empty diff or no commit after implementation

Use `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md`. Do not continue to the next phase.

## If MVP appears complete

Run `context/foundation/quality-bar.md` checks.
If all pass, run `prompts/FINAL_SELF_REVIEW_PROMPT.md` (read-only).
