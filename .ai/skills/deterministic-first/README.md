# Skill: deterministic-first

Use whenever AI, scoring, reports, or analysis boundaries are involved.

Rules:

- deterministic analyzer is the source of truth,
- OpenAI is optional,
- OpenAI may interpret but not decide,
- AI failure must not break deterministic analysis,
- score must be reproducible,
- tests must not call real APIs.
