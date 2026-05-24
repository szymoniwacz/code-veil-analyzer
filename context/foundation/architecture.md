# Architecture

Before changing this architecture, use `.ai/skills/architecture-review/README.md`.

Layering:

```text
CLI
  -> scanner
  -> deterministic analyzer
  -> heuristics
  -> scoring
  -> reporting
  -> optional AI interpretation
  -> validation
```

The deterministic path must work without OpenAI.
