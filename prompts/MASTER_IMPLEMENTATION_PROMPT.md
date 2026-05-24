# MASTER IMPLEMENTATION PROMPT — Code Veil Analyzer

You are working in the `code-veil-analyzer` repository.

Build the complete Python MVP, but do it incrementally with local commits.

## Read first

Read:

- `AGENTS.md`
- `.cursor/rules/skill-routing.mdc`
- `.cursor/rules/environment.mdc`
- `.cursor/rules/workflow.mdc`
- `context/foundation/*`
- `schemas/*`

## Critical skill routing rule

Before each milestone, explicitly read and use the matching skill files.

At the start of each milestone, write:

```text
Using skills: <skill-name>, <skill-name>
```

Required phase-to-skill mapping:

| Phase | Required skills |
|---|---|
| Bootstrap | `environment-mise`, `commit-strategy` |
| CLI | `architecture-review`, `testing-discipline`, `commit-strategy` |
| Scanner | `architecture-review`, `repo-consistency`, `testing-discipline` |
| Signals | `heuristic-design`, `deterministic-first`, `testing-discipline` |
| Scoring | `heuristic-design`, `deterministic-first`, `reporting-contracts` |
| Reporting | `reporting-contracts`, `testing-discipline` |
| OpenAI | `deterministic-first`, `openai-validation`, `testing-discipline` |
| Refactor/polish | `safe-refactor`, `repo-consistency`, `commit-strategy` |

## Environment

This repo uses mise.

Forbidden:

- plain `python`
- plain `pip`
- plain `pytest`
- plain `ruff`
- plain `mypy`
- system Python

Required:

- `mise exec -- python ...`
- `mise exec -- python -m pip ...`
- `mise exec -- pytest`
- `mise exec -- ruff check .`
- `mise exec -- mypy src`

## Local-only git

Create local commits only.

Do not push, fetch, pull, create PRs, create tags, create releases, or modify remotes.

## Required implementation phases

1. Bootstrap Python package structure.
2. Add CLI skeleton.
3. Add repository scanner.
4. Add deterministic analysis model.
5. Implement maintainability heuristics.
6. Add deterministic scoring.
7. Add text and JSON reporting.
8. Add tests and fixtures.
9. Add optional OpenAI interpretation.
10. Validate AI interpretation output.
11. Document usage.
12. Final polish.

After each phase:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- mypy src
git status
git diff --stat
git add ...
git commit -m "..."
```

## MVP requirements

CLI:

```bash
mise exec -- code-veil --help
mise exec -- code-veil analyze .
mise exec -- code-veil analyze . --format json
mise exec -- code-veil analyze . --format json --output reports/analysis.json
mise exec -- code-veil analyze . --with-ai
```

Core signals:

- wrapper inflation,
- false modularity,
- shallow abstraction,
- duplicate intent,
- naming camouflage.

OpenAI:

- optional,
- disabled by default,
- validates JSON output,
- does not change deterministic score,
- tested with fake client only.

## Final answer

Include:

- skills used per phase,
- commits created,
- commands run,
- test/lint/type results,
- manual verification commands,
- known limitations.
