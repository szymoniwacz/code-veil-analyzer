# Skill: testing-discipline

Use before writing or running tests.

Rules:

- pytest for tests,
- fake AI clients only,
- no real API calls,
- use fixtures for sample repos,
- test behavior, not private implementation.

All commands through mise:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
```

Or: `mise run check`
