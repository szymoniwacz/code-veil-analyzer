# Skill: openai-validation

Use before implementing OpenAI prompt building, client code, response parsing, or validation.

Rules:

- output must be JSON,
- validate against schema,
- reject invalid output,
- do not let AI override deterministic score,
- include uncertainty notes,
- do not invent file paths or signals,
- tests use fake clients only.
