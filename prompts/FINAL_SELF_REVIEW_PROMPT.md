# FINAL SELF-REVIEW PROMPT

Run only after implementation and local commits are complete.

Do not modify code.
Do not refactor.
Do not commit.

Use skills:

- `architecture-review`
- `heuristic-design`
- `reporting-contracts`
- `deterministic-first`

Review whether the project itself shows:

- shallow abstractions,
- false modularity,
- wrapper inflation,
- duplicate intent,
- naming camouflage,
- fake cleanliness,
- weak OpenAI validation,
- unrealistic commit history.

Run:

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- mypy src
mise exec -- code-veil analyze .
mise exec -- code-veil analyze . --format json --output reports/self-analysis.json
```

Return:

- self-analysis score,
- strongest findings,
- false positives,
- false negatives,
- whether the tool detects its own weaknesses,
- LinkedIn-worthy insight.
