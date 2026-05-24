# MVP Scope

## Must have

- Python package using `pyproject.toml`
- CLI command: `code-veil analyze PATH` (invoke in development with `mise exec -- code-veil analyze PATH`)
- deterministic repository scanner
- file filtering and ignored directories
- maintainability illusion heuristics
- risk score 0..100
- risk label: low / medium / high
- text output
- JSON output
- output file support
- pytest test suite
- fixture repositories
- Ruff config
- GitHub Actions CI
- README with examples

## Should have

- categories for findings:
  - fake_modularity
  - wrapper_inflation
  - duplicate_intent
  - shallow_abstraction
  - architectural_camouflage
  - over_fragmentation
- severity levels:
  - low
  - medium
  - high
- confidence score per finding, deterministic, 0..1
- skipped files summary

## Could have

- optional OpenAI interpretation using `--ai` (disabled by default)
- validated AI response schema
- graceful error if `OPENAI_API_KEY` is missing

## Must not have

- Rails wrapper
- Ruby gem wrapper
- web UI
- GitHub App
- database
- vector search
- code modification
- auto-fix
- PR comments

## MVP philosophy

Small, clear, deterministic.

Do not make the first version too clever.
