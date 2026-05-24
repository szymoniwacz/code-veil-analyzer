# AGENTS.md — Code Veil Analyzer

You are working on **Code Veil Analyzer**.

It is a Python CLI tool for detecting hidden architectural risk and maintainability illusions in codebases.

## Non-negotiable environment rule

This repository uses `mise`.

Never use:

- plain `python`
- plain `pip`
- plain `pytest`
- plain `ruff`
- plain `mypy`
- system Python

Always use:

- `mise exec -- python ...`
- `mise exec -- python -m pip ...`
- `mise exec -- pytest ...`
- `mise exec -- ruff check .`
- `mise exec -- mypy src`

## Core concept

Code can look clean while hiding structural risk.

Detect signals such as:

- wrapper inflation,
- false modularity,
- shallow abstraction,
- duplicate intent,
- naming camouflage,
- pass-through layer accumulation,
- weak responsibility spread.

## Skill routing

Do not treat `.ai/skills` as passive documentation.

Before each type of work, read the matching skill file.

| Work type | Required skill file |
|---|---|
| package/bootstrap/setup | `.ai/skills/environment-mise/README.md` |
| architecture/folder/module decisions | `.ai/skills/architecture-review/README.md` |
| heuristics/scoring/signals | `.ai/skills/heuristic-design/README.md` |
| deterministic vs AI boundary | `.ai/skills/deterministic-first/README.md` |
| naming/imports/repo consistency | `.ai/skills/repo-consistency/README.md` |
| tests/lint/type checks | `.ai/skills/testing-discipline/README.md` |
| commits/local git flow | `.ai/skills/commit-strategy/README.md` |
| JSON output/schema/report contracts | `.ai/skills/reporting-contracts/README.md` |
| OpenAI adapter/validation | `.ai/skills/openai-validation/README.md` |
| refactoring/polish | `.ai/skills/safe-refactor/README.md` |

Canonical entry prompt: `prompts/MASTER_IMPLEMENTATION_PROMPT.md`

Canonical schemas: `schemas/analysis-report.schema.json`, `schemas/openai-response.schema.json`

## Required skill use markers

When starting each milestone, explicitly state in your plan:

```text
Using skills: <skill-name>, <skill-name>
```

Example:

```text
Using skills: environment-mise, architecture-review, commit-strategy
```

## Local-only git policy

You may create local commits.

You must not:

- push,
- fetch,
- pull,
- create PRs,
- create releases,
- create tags,
- modify remotes,
- publish artifacts.

## Commit workflow

Do not implement the whole project in one giant commit.

After every meaningful milestone:

1. run checks with `mise exec -- ...`,
2. inspect diff,
3. create a local commit,
4. continue.

Commit messages must be:

- short,
- realistic,
- imperative,
- max 72 characters,
- no AI wording,
- no generated-style wording.

## Final response

Report:

- skills used per phase,
- commits created,
- files changed,
- commands run,
- test/lint/type result,
- known limitations,
- manual verification commands.
