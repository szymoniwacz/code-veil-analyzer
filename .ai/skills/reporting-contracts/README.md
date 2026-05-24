# Skill: reporting-contracts

Use before changing JSON schemas, report models, renderers, or output format.

Read: `.ai/skills/reporting-contracts/README.md` (this file)

Canonical schemas:

- Analysis report: `schemas/analysis-report.schema.json`
- OpenAI interpretation: `schemas/openai-response.schema.json`

Human-readable mirrors:

- `context/contracts/report.schema.json`
- `context/contracts/ai-response-contract.md`

Examples:

- `context/examples/report-json-example.json`
- `context/examples/report-text-example.md`

Rules:

- JSON output is a contract; do not break it casually.
- Include evidence for every finding.
- Validate schema in tests.
- Keep text output concise and senior-friendly.
- AI interpretation is optional and separate from deterministic fields.
