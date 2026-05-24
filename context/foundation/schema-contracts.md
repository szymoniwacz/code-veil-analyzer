# Schema contracts

Canonical JSON schemas for the generated application:

| Contract | Canonical file | Mirror |
|---|---|---|
| Analysis report | `schemas/analysis-report.schema.json` | `context/contracts/report.schema.json` |
| OpenAI interpretation | `schemas/openai-response.schema.json` | `context/contracts/ai-response-contract.md` |

When implementing models, renderers, or tests, treat `schemas/` as source of truth.
Keep mirrors in sync if you change field names or enums.

Examples: `context/examples/report-json-example.json`, `context/examples/report-text-example.md`

Before changing output shape, use `.ai/skills/reporting-contracts/README.md`.
