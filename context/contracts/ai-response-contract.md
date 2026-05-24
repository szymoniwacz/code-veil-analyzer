# Optional AI Response Contract

AI is optional.
The deterministic report is the source of truth.

If `--ai` is implemented, AI must return strict JSON matching this shape:

```json
{
  "summary": "Short interpretation of deterministic findings.",
  "review_focus": [
    "Concrete area a reviewer should inspect."
  ],
  "caveats": [
    "Reason this interpretation may be incomplete."
  ]
}
```

Rules:

- Do not accept markdown-wrapped JSON unless safely stripped and parsed.
- Reject invalid JSON.
- Reject missing fields.
- Reject wrong types.
- Reject overconfident claims.
- Do not let AI invent files not present in deterministic findings.
- Do not let AI change risk_score or risk_label.
- Do not persist prompts or raw code.

If invalid:

- show deterministic report normally
- add a warning if useful
- do not fail the entire analysis unless explicitly requested
