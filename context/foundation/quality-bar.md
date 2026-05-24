# Quality Bar

Before final completion:

```bash
mise exec -- python -V
mise exec -- python -m pip install -e ".[dev]"
mise exec -- python -m pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- python -m code_veil_analyzer.cli --help
mise exec -- python -m code_veil_analyzer.cli analyze .
mise exec -- python -m code_veil_analyzer.cli analyze . --format json
```

Required:
- all tests pass,
- lint passes,
- formatting check passes,
- CLI help works,
- CLI can analyze current repository,
- JSON output validates against schema,
- README explains deterministic-first philosophy,
- local commits exist for meaningful milestones.
