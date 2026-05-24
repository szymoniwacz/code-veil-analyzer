# Skill: architecture-review

Use before changing architecture, package structure, module boundaries, CLI contracts, analyzer layers, scoring, or AI boundaries.

Checklist:

- Is CLI thin?
- Is scanner separate from analysis?
- Are heuristics separate from scoring?
- Is reporting separate from business logic?
- Is OpenAI optional and outside deterministic core?
- Is validation separate from prompt building?
- Is the structure simpler than the problem, not bigger than it?

Avoid:

- speculative abstractions,
- duplicated pipelines,
- framework-like structure before behavior exists,
- mixing AI interpretation with deterministic scoring.
