# Code Veil Analyzer

Detect hidden architectural risk and maintainability illusions in codebases.

## Idea

Clean-looking code is not always maintainable.

Code Veil Analyzer looks for patterns where a repository appears structured, but may hide:
- fake modularity,
- wrapper inflation,
- shallow abstractions,
- duplicated intent,
- fragmented conventions,
- architectural camouflage.

## Environment

This project uses mise.

```bash
mise exec -- python -V
mise exec -- python -m pip install -e ".[dev]"
mise exec -- python -m pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
```

## Usage

```bash
mise exec -- code-veil analyze .
mise exec -- code-veil analyze . --format json
mise exec -- code-veil analyze . --output reports/code-veil.json
```

## Optional AI interpretation

The deterministic analyzer works without OpenAI.

OpenAI can optionally interpret deterministic findings, but all AI output is schema-validated and never replaces deterministic scoring.

## Philosophy

This is not a linter.
This is not a formatter.
This is not an AI wrapper.

It is an engineering analysis experiment focused on hidden maintainability risk.
