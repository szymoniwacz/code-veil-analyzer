# Code Veil Analyzer — AI Execution Pack v5

This pack is designed for generating the Python MVP of **Code Veil Analyzer** in Cursor.

This version explicitly routes skills by name. Cursor is not expected to guess when to use `.ai/skills/*`.

Start with:

```text
prompts/MASTER_IMPLEMENTATION_PROMPT.md
```

Core rules:

- use `mise` for all commands,
- build incrementally,
- commit locally after each milestone,
- never push,
- deterministic core first,
- optional OpenAI only with strict validation,
- final self-review happens only after implementation.
