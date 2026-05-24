# Architecture

Before changing this architecture, use `.ai/skills/architecture-review/README.md`.

Canonical package layout uses `src/code_veil/`.

Layering:

```text
CLI (src/code_veil/cli.py)
  -> scanner
  -> deterministic analyzer
  -> heuristics
  -> scoring
  -> reporting
  -> optional AI interpretation
  -> validation
```

The deterministic path must work without OpenAI.

Report JSON must match `schemas/analysis-report.schema.json`.
AI JSON must match `schemas/openai-response.schema.json`.
