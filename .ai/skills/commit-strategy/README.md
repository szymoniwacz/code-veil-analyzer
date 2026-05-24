# Skill: commit-strategy

Use before every commit.

Before committing:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- mypy src
git status
git diff --stat
```

Commit locally only.
Do not push.
Do not tag.
Do not create PR.

Good commit messages:

- Bootstrap Python package structure
- Add repository scanner
- Implement maintainability signals
- Add report schema validation
- Document CLI usage
