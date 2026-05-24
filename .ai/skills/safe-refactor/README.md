# Skill: safe-refactor

Use before refactoring or polishing.

Rules:

- preserve CLI behavior,
- preserve JSON contract,
- keep changes scoped,
- run mise checks before commit (`mise exec -- pytest`, `mise exec -- ruff check .`, etc.),
- avoid broad rewrites,
- refactor only with tests.
