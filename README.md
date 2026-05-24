# Code Veil Analyzer — AI Execution Pack v6

This pack generates the Python MVP of **Code Veil Analyzer** in Cursor.

## Start here

```text
prompts/MASTER_IMPLEMENTATION_PROMPT.md
```

Paste the full master prompt into Cursor. It defines 15 incremental phases with explicit skill routing, mise commands, and local commits.

## Supporting prompts

| Prompt | When |
|---|---|
| `MASTER_IMPLEMENTATION_PROMPT.md` | Initial full MVP generation |
| `CURSOR_RESUME_PROMPT.md` | Continue after interruption |
| `FINAL_SELF_REVIEW_PROMPT.md` | After MVP is complete (read-only review) |
| `LINKEDIN_POST_GENERATION_PROMPT.md` | After self-review |
| `ONE_SHOT_CURSOR_PROMPT.md` | Deprecated; redirects to master |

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
