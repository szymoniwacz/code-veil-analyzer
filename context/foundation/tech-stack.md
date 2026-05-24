# Tech Stack

Before environment work, use `.ai/skills/environment-mise/README.md`.

- Python 3.12 managed by `mise`
- Typer for CLI
- Rich for text output
- Pydantic for models
- jsonschema for report validation
- pytest for tests
- ruff for linting
- mypy for type checking
- optional OpenAI SDK

Commands must use `mise exec --` or `mise run <task>`:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil analyze PATH
mise run check
```
