# FINAL SELF-REVIEW PROMPT

Run only after implementation and local commits are complete.

Do not modify code.
Do not refactor.
Do not commit.
Do not push.

## Read first

- `context/foundation/limitations.md`
- `context/foundation/anti-patterns.md`
- `.ai/skills/architecture-review/README.md`
- `.ai/skills/heuristic-design/README.md`
- `.ai/skills/reporting-contracts/README.md`
- `.ai/skills/deterministic-first/README.md`

State:

```text
Using skills: architecture-review, heuristic-design, reporting-contracts, deterministic-first
```

## Review questions

Does the generated project show:

- shallow abstractions,
- false modularity,
- wrapper inflation,
- duplicate intent,
- naming camouflage,
- fake cleanliness,
- weak OpenAI validation,
- unrealistic commit history (one mega commit)?

## Commands

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil analyze .
mise exec -- code-veil analyze . --format json --output reports/self-analysis.json
git log --oneline -15
```

## Return

- self-analysis risk_score and risk_label,
- strongest findings on the project itself,
- likely false positives,
- likely false negatives,
- whether the tool detects its own weaknesses,
- whether JSON validates against `schemas/analysis-report.schema.json`,
- one LinkedIn-worthy insight (do not write the post yet; see `LINKEDIN_POST_GENERATION_PROMPT.md`).
