# Architecture

Before changing layout or boundaries, use `.ai/skills/architecture-review/README.md`.

## Package layout

```text
src/code_veil/
  __init__.py
  __main__.py
  cli.py
  analyzer.py
  scanner.py
  scoring.py
  models.py
  renderers/
    __init__.py
    text.py
    json.py
  heuristics/
    __init__.py
    base.py
    fake_modularity.py
    wrapper_inflation.py
    duplicate_intent.py
    shallow_abstraction.py
    over_fragmentation.py
    architectural_camouflage.py
  ai/
    __init__.py
    adapter.py
    schemas.py
    validator.py

tests/
  fixtures/
    clean_project/
    illusion_project/
  test_cli.py
  test_analyzer.py
  test_scoring.py
  test_json_output.py
  test_heuristics.py
```

## Responsibility map

| Component | Responsibility |
|---|---|
| `cli.py` | Parse CLI options and call analyzer |
| `scanner.py` | Walk repository and collect analyzable files |
| `analyzer.py` | Coordinate scanner, heuristics, scoring |
| `heuristics/*` | Detect deterministic maintainability illusion signals |
| `models.py` | Pydantic models for findings and reports |
| `scoring.py` | Convert findings into risk_score and risk_label |
| `renderers/text.py` | Human-readable terminal output |
| `renderers/json.py` | JSON serialization |
| `ai/*` | Optional validated OpenAI interpretation |

## Data flow

```text
CLI args
  -> scanner
  -> source file summaries
  -> heuristics
  -> findings
  -> scoring
  -> report model
  -> text/json renderer
  -> stdout or file
```

## Deterministic-first rule

The core report must be fully generated without AI.

AI interpretation adds a separate optional field validated against `schemas/openai-response.schema.json`.

If AI output is invalid, omit it.
Do not let invalid AI output break normal deterministic analysis.

## Scoring

See `context/foundation/scoring.md`.

Risk score 0..100, labels low / medium / high.
