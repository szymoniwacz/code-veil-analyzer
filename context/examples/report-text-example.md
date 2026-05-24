# Example analysis report (text)

Illustrative output for README and tests. Values are examples only.

```text
Code Veil Analyzer v0.1.0
Analyzed: tests/fixtures/illusion_project

Risk score: 58 / 100 (medium)
Files analyzed: 12 | Skipped: 3 | Findings: 4

Findings

[MEDIUM] fake_modularity (confidence 0.72)
Several modules split orchestration without clear responsibility boundaries.
  - managers/order_manager.py — 8 of 9 methods delegate without local logic
  - handlers/request_handler.py — thin pass-through to services layer

[MEDIUM] wrapper_inflation (confidence 0.68)
Repeated wrapper layers add naming without transformation.
  - wrappers/base_wrapper.py — 6 one-line delegation methods

[LOW] duplicate_intent (confidence 0.55)
Similar naming families suggest duplicated intent.
  - adapters/report_adapter.py, adapters/summary_adapter.py

[LOW] architectural_camouflage (confidence 0.50)
Architecture-like names without clear data flow separation.
  - services/engine.py — generic orchestrator naming, minimal logic
```

## Example JSON

See `context/examples/report-json-example.json`.

Validate generated output against `schemas/analysis-report.schema.json`.
