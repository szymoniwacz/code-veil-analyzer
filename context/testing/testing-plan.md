# Testing Plan

Before writing tests, use `.ai/skills/testing-discipline/README.md`.

## Test categories

| Area | Tests |
|---|---|
| CLI | help, analyze path, JSON flag, output file, min-severity |
| Scanner | ignores `.git`, `.venv`, `node_modules`, binary files |
| Models | report validation, score range |
| Scoring | low/medium/high thresholds, cap at 100 |
| Heuristics | each heuristic has at least one positive fixture |
| JSON output | valid JSON against `schemas/analysis-report.schema.json` |
| Text output | includes score, label, findings |
| AI optional | no API key handled safely; invalid AI JSON rejected; fake client only |

## Fixtures

Create at least:

```text
tests/fixtures/clean_project/
  app.py
  services.py

tests/fixtures/illusion_project/
  managers/
  handlers/
  adapters/
  wrappers/
```

The clean fixture should produce low risk.
The illusion fixture should produce medium or high risk.

## Commands (mise only)

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil analyze tests/fixtures/clean_project
mise exec -- code-veil analyze tests/fixtures/illusion_project --format json
```

Or: `mise run check`
