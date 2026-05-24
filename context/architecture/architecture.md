# Architecture

## Proposed package layout

```text
code_veil/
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
| `scoring.py` | Convert findings/signals into risk score and label |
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

AI interpretation can only add a separate optional section:

```json
"ai_interpretation": {
  "summary": "...",
  "review_focus": ["..."],
  "caveats": ["..."]
}
```

If AI output is invalid, omit it or mark it as rejected.
Do not let invalid AI output break normal deterministic analysis.

## Scoring idea

Risk score 0..100.

Example weights:

- fake modularity: up to 25
- wrapper inflation: up to 20
- duplicate intent: up to 20
- shallow abstraction: up to 15
- over-fragmentation: up to 10
- architectural camouflage: up to 10

Cap at 100.

Risk labels:

- 0-29 low
- 30-69 medium
- 70-100 high
