# Quality Bar

Before final completion, use `.ai/skills/testing-discipline/README.md`.

```bash
mise exec -- python -V
mise exec -- python -m pip install -e ".[dev]"
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
mise exec -- code-veil analyze tests/fixtures/clean_project
mise exec -- code-veil analyze tests/fixtures/illusion_project --format json
mise exec -- code-veil analyze . --format json --output reports/self-analysis.json
```

Or: `mise run check`

Required:

- all tests pass,
- lint and format checks pass,
- mypy passes on `src/`,
- CLI help works,
- JSON output validates against `schemas/analysis-report.schema.json`,
- README explains deterministic-first philosophy,
- local commits exist for meaningful milestones,
- no push.
