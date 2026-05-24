# Skill: environment-mise

Use when setting up or running anything.

Rules:

- mise is the source of truth.
- never use system Python.
- never run plain `python`, `pip`, `pytest`, `ruff`, or `mypy`.
- always run commands through `mise exec --`.

Required setup checks:

```bash
mise exec -- python --version
mise exec -- python -m pip --version
```

Recommended install pattern:

```bash
mise exec -- python -m pip install -e '.[dev]'
```

Verification commands:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- mypy src
```
