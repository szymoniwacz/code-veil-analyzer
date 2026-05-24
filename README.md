# Code Veil Analyzer — AI Execution Pack v6

This pack generates the Python MVP of **Code Veil Analyzer** in Cursor.

## Which prompt to use

| Goal | Prompt |
|---|---|
| Build the MVP | `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` |
| Verify the pack before building | `prompts/VERIFY_PACK_READY_PROMPT.md` |
| Cursor changed nothing / empty diff | `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md` |
| MVP finished — review only | `prompts/FINAL_SELF_REVIEW_PROMPT.md` |
| Post ideas after self-review | `prompts/LINKEDIN_POST_GENERATION_PROMPT.md` |

## Two roles — do not confuse them

| File | Role |
|---|---|
| `prompts/MASTER_IMPLEMENTATION_PROMPT.md` | **Specification** — phases, skills, files, commit messages, success criteria |
| `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` | **Execution entrypoint** — paste this to build the MVP |

- **Do not paste `MASTER_IMPLEMENTATION_PROMPT.md` directly** unless debugging phase content.
- **Do not use old one-shot prompts** (`ONE_SHOT_CURSOR_PROMPT`, `START_IMPLEMENTATION`, `EXECUTE_PHASE`, `CURSOR_RESUME`) — removed; use phase-by-phase instead.

Interrupted mid-build? Inspect `git log`, find the next unfinished phase in `MASTER`, then paste `PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` again.

## Core rules

- use `mise` for all Python/test/lint/type commands,
- build incrementally with local commits,
- never push,
- deterministic core first,
- optional `--ai` with strict JSON validation,
- canonical schemas in `schemas/`.

## Environment

All executable commands use mise:

```bash
mise exec -- python -V
mise exec -- python -m pip install -e '.[dev]'
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
```

Or use mise tasks (same managed `.venv`):

```bash
mise run check
mise run test
mise run lint
```

## Key docs

- Agent instructions: `AGENTS.md`
- Skill routing: `.cursor/rules/skill-routing.mdc`
- Product scope: `context/foundation/mvp-scope.md`
- Architecture: `context/architecture/architecture.md`
- Report contract: `schemas/analysis-report.schema.json`
- OpenAI contract: `schemas/openai-response.schema.json`
