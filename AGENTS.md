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
- `mise exec -- ruff format --check .`
- `mise exec -- mypy src`
- `mise exec -- code-veil ...`
- `mise run <task>` (e.g. `mise run check`, `mise run test`)

See `.ai/skills/environment-mise/README.md` for the full command reference.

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

## Skill routing (mandatory)

Do not treat `.ai/skills` as passive documentation.

Before each phase or milestone:

1. Read every skill file listed for that phase.
2. Write the required marker (see below).
3. Only then start implementation.

### All skills and exact paths

| Skill | Path |
|---|---|
| environment-mise | `.ai/skills/environment-mise/README.md` |
| architecture-review | `.ai/skills/architecture-review/README.md` |
| heuristic-design | `.ai/skills/heuristic-design/README.md` |
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| openai-validation | `.ai/skills/openai-validation/README.md` |
| safe-refactor | `.ai/skills/safe-refactor/README.md` |

### Work-type routing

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

Canonical entry prompt: `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md`

Phase specs and commit messages: `prompts/MASTER_IMPLEMENTATION_PROMPT.md`

Canonical schemas: `schemas/analysis-report.schema.json`, `schemas/openai-response.schema.json`

## Required skill use marker

**Before starting any phase**, the agent must write:

```text
Using skills: <skill-name>, <skill-name>
```

Then list the paths read, for example:

```text
Using skills: environment-mise, architecture-review, commit-strategy
Read:
- .ai/skills/environment-mise/README.md
- .ai/skills/architecture-review/README.md
- .ai/skills/commit-strategy/README.md
```

Do not skip the marker. Do not guess skills. Use the phase mapping in `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.

## Phase gates (mandatory)

Read `.cursor/rules/phase-gates.mdc` before every implementation phase.

The repository evolution is part of the deliverable.

The task is not complete unless `git log` shows multiple local commits corresponding to phases.

Do not batch multiple phases before committing.

If git diff is empty during an implementation phase, stop and diagnose instead of continuing.

If you only wrote a plan and did not edit files, the phase failed.

### Failed phase — do not continue

- implementation phase with empty git diff = **FAILED phase**
- no next phase without local commit (except read-only phases 1 and 15)
- no next phase if checks failed
- no next phase if commit failed
- no next phase if only planning happened
- implementation phases must modify real repository files

### Mandatory gate flow (implementation phases)

1. run mise checks,
2. `git status --short`,
3. `git diff --stat`,
4. `git diff --name-only`,
5. verify files actually changed,
6. `git add <relevant files>`,
7. `git commit -m "..."`,
8. `git log --oneline -1`,
9. only then continue to the next phase.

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

Use `.ai/skills/commit-strategy/README.md` before every commit.

Commit messages must be:

- short,
- realistic,
- imperative,
- max 72 characters,
- no AI wording,
- no generated-style wording.

## Final response

Report:

- skills used per phase (names and paths),
- commits created,
- files changed,
- commands run,
- test/lint/type result,
- known limitations,
- manual verification commands.
