# LinkedIn Post Generation Prompt

Use after MVP implementation and `FINAL_SELF_REVIEW_PROMPT.md`.

Do not modify code or commit.

## Angle

Write a senior engineering post.

Do not write "I built an AI tool".

Focus on one surprising observation from self-analysis or fixture comparison:

- code looked clean but structure was weak,
- tests passed but maintainability risk appeared,
- deterministic signals found what visual review missed,
- OpenAI was useful only after schema validation,
- the tool flagged patterns in its own codebase.

## Inputs to reference

- `context/foundation/product.md`
- `context/foundation/limitations.md`
- `reports/self-analysis.json` if present
- `context/examples/report-text-example.md`

## Return

- post (under 1300 characters preferred),
- first comment with technical detail,
- visual idea (diagram or screenshot concept),
- 3 alternate hooks.

Tone: practical, no hype, no influencer language.
