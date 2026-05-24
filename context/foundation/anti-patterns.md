# Anti-patterns

Avoid in both the execution pack and the generated application:

- one giant commit,
- plain system Python commands (always use `mise exec --`),
- contradictory JSON schemas or field names,
- AI wrapper architecture,
- scoring by vibes,
- linter clone behavior,
- overbuilt framework,
- README-first hype,
- self-review contamination (modifying code during read-only review),
- `--with-ai` or other CLI flags not documented in master prompt,
- mixed package names (`code_veil` vs `code_veil_analyzer`).

Prefer:

- one canonical report schema (`schemas/analysis-report.schema.json`),
- one canonical OpenAI schema (`schemas/openai-response.schema.json`),
- `src/code_veil/` package layout,
- incremental local commits with mise checks.
