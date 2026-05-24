# Skill: environment-mise

Use when setting up or running anything.

Rules:

- mise is the source of truth.
- never use system Python.
- never run plain `python`, `pip`, `pytest`, `ruff`, `mypy`, or `code-veil`.
- always run commands through `mise exec --` or `mise run <task>`.

`mise.toml` pins Python 3.12 and creates a local `.venv`.
Tasks in `mise.toml` run inside that managed environment.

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
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
```

Equivalent mise tasks (same managed `.venv`):

```bash
mise run test
mise run lint
mise run format-check
mise run typecheck
mise run check
```
