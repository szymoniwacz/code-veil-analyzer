# Skill: commit-strategy

Use before every commit during implementation phases.

Commit verification is part of the phase, not an optional cleanup step.

The agent must not summarize a phase as complete unless the local commit exists.

Commit locally only.
Do not push.
Do not tag.
Do not create PR.

## Strict commit checklist

Run in order. Do not skip steps.

### Before commit

1. run required mise checks,
2. `git status --short`,
3. `git diff --stat`,
4. `git diff --name-only`,
5. verify changed files match the current phase,
6. do not stage unrelated files.

Required checks (when applicable):

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
```

### Commit

1. `git add` only relevant files,
2. `git commit -m "<phase commit message>"`.

### After commit

1. `git log --oneline -1`,
2. `git status --short`,
3. verify the expected commit exists.

Only then may the agent continue to the next phase.

## Failure rules

- if `git diff` is empty, stop,
- if `git commit` fails, stop,
- if `git log --oneline -1` does not show the expected commit, stop,
- if working tree contains unexpected files, stop and report,
- never continue to the next phase after failed commit verification.

## Good commit messages

- Bootstrap Python package structure
- Add CLI skeleton
- Add repository scanner
- Add deterministic analysis models
- Add maintainability heuristics
- Add deterministic risk scoring
- Add report renderers
- Validate report schema
- Add OpenAI interpretation adapter
- Validate OpenAI responses
- Document CLI workflow

## Bad commit messages

- Update files
- Fix stuff
- Generate project
- AI changes
- Final app
- Big implementation

Messages must be short, imperative, max 72 characters, and describe the phase outcome.
