# OpenAI Layer

Before OpenAI work, use:

- `.ai/skills/deterministic-first/README.md`
- `.ai/skills/openai-validation/README.md`

OpenAI is optional.
Activated only by `--ai`.
Disabled by default.

It may interpret deterministic evidence only.
It must not override deterministic findings, score, or label.

All output must validate against `schemas/openai-response.schema.json`.

Tests use fake clients only; no real API calls in pytest.

See `context/contracts/ai-response-contract.md` for failure behavior.
