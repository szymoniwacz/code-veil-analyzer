# Limitations

Code Veil Analyzer is a review aid, not proof of bad code.

## Known limitations

- Heuristics are approximate; they produce signals for human review, not verdicts.
- Python-focused MVP; other languages may be scanned but heuristics target Python patterns.
- Naming-based signals can false-positive on legitimate domain vocabulary.
- Small repos may not have enough structure to trigger meaningful signals.
- Cannot detect runtime behavior, test quality, security issues, or team conventions.
- Optional AI interpretation may add context but must never replace deterministic findings.
- Self-analysis of this tool may flag its own abstractions; treat as feedback, not failure.

## Not in scope (MVP)

- auto-fix or code modification,
- PR comments or GitHub integration,
- web UI,
- embeddings or vector search,
- replacing linters, formatters, or security scanners.

## When results are weak

- very small fixtures or toy projects,
- generated or minified code,
- monorepos with mixed languages,
- repos with heavy generated artifacts not excluded by scanner.

Report limitations honestly in README.
