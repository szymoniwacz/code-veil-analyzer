# ONE SHOT CURSOR PROMPT — Deprecated entry point

**Use `prompts/MASTER_IMPLEMENTATION_PROMPT.md` instead.**

This file is kept for reference. The master prompt is the canonical one-paste entry point.
It includes 15 incremental phases, explicit skill routing, mise commands, and local commit workflow.

If you paste this file by mistake, stop and paste `MASTER_IMPLEMENTATION_PROMPT.md`.

## Quick pointer

- Start: `prompts/MASTER_IMPLEMENTATION_PROMPT.md`
- Resume: `prompts/CURSOR_RESUME_PROMPT.md`
- Self-review (after MVP): `prompts/FINAL_SELF_REVIEW_PROMPT.md`
- Rules: `AGENTS.md`, `.cursor/rules/*`
- Skills: `.ai/skills/*/README.md`

All commands must use mise:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil analyze tests/fixtures/clean_project
```

Do not push.
