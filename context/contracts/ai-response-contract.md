# Optional AI Response Contract

AI is optional.
The deterministic report is the source of truth.

Canonical schema: `schemas/openai-response.schema.json`

Activate only with `--ai` (disabled by default).
Without `OPENAI_API_KEY`, deterministic analysis must still succeed.

## Required JSON shape

```json
{
  "summary": "Short interpretation of deterministic findings.",
  "risk_interpretation": [
    {
      "signal_id": "finding-category-or-stable-id",
      "interpretation": "What a reviewer should consider.",
      "confidence": "medium"
    }
  ],
  "review_focus": [
    "Concrete area a reviewer should inspect."
  ],
  "uncertainty_notes": [
    "Reason this interpretation may be incomplete."
  ],
  "referenced_signal_ids": [
    "finding-category-or-stable-id"
  ]
}
```

Field rules:

- `confidence` in `risk_interpretation` is `"low"`, `"medium"`, or `"high"`.
- `referenced_signal_ids` must reference categories or stable ids from deterministic findings only.
- Do not invent files, paths, or findings not present in the deterministic report.

## Validation rules

Before accepting AI output:

1. Read `.ai/skills/openai-validation/README.md`
2. Parse strict JSON (strip markdown fences only if safely detected)
3. Validate against `schemas/openai-response.schema.json`
4. Reject missing fields, wrong types, and hallucinated references

## Failure behavior

If validation fails:

- emit deterministic report normally,
- omit or null `ai_interpretation`,
- optionally warn on stderr,
- do not change `risk_score`, `risk_label`, or `findings`,
- do not fail the entire CLI unless explicitly requested.

## Tests

- use fake OpenAI clients only,
- no real API calls in pytest,
- cover missing key, invalid JSON, schema mismatch, and happy path.
