# Skill: heuristic-design

Use before implementing signals, scoring, or heuristics.

Read: `.ai/skills/heuristic-design/README.md` (this file)

Good heuristic properties:

- deterministic,
- explainable,
- evidence-based,
- testable,
- not overconfident.

Each finding in the report must include:

- category (one of the six MVP categories),
- severity: low / medium / high,
- confidence: 0..1,
- message,
- evidence: list of `{ path, detail }`.

MVP categories:

- fake_modularity
- wrapper_inflation
- duplicate_intent
- shallow_abstraction
- over_fragmentation
- architectural_camouflage

Scoring weights: see `context/foundation/scoring.md`.

Also read:

- `context/architecture/heuristics.md`
- `.ai/skills/deterministic-first/README.md`
