# Code Veil Analyzer

Detect hidden architectural risk and maintainability illusions in codebases.

## Idea

Clean-looking code is not always maintainable.

Code Veil Analyzer looks for patterns where a repository appears structured, but may hide:

- fake modularity,
- wrapper inflation,
- shallow abstractions,
- duplicated intent,
- over-fragmentation,
- architectural camouflage.

## Environment

This project uses mise.

```bash
mise exec -- python -V
mise exec -- python -m pip install -e ".[dev]"
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
```

## Usage

```bash
mise exec -- code-veil analyze .
mise exec -- code-veil analyze . --format json
mise exec -- code-veil analyze . --format json --output reports/code-veil.json
mise exec -- code-veil analyze . --min-severity medium
mise exec -- code-veil analyze . --ai
```

## Optional AI interpretation

The deterministic analyzer works without OpenAI.

With `--ai`, OpenAI may interpret deterministic findings.
All AI output is validated against `schemas/openai-response.schema.json`.
AI never replaces deterministic scoring.

## Philosophy

This is not a linter.
This is not a formatter.
This is not an AI wrapper.

It is an engineering analysis tool focused on hidden maintainability risk.

See `context/foundation/limitations.md` for known limitations.
