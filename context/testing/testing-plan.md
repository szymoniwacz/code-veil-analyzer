# Testing Plan

## Test categories

| Area | Tests |
|---|---|
| CLI | help, analyze path, JSON flag, output file |
| Scanner | ignores `.git`, `.venv`, `node_modules`, binary files |
| Models | report validation, score range |
| Scoring | low/medium/high thresholds, cap at 100 |
| Heuristics | each heuristic has at least one positive fixture |
| JSON output | valid JSON and stable keys |
| Text output | includes score, label, findings |
| AI optional | no API key handled safely; invalid AI JSON rejected |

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

## Commands

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m code_veil analyze tests/fixtures/clean_project
python -m code_veil analyze tests/fixtures/illusion_project --format json
```
