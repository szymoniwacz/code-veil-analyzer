# Install this pack in an existing repository

1. Unzip this pack.
2. Copy the contents into the root of `code-veil-analyzer`.
3. Open the repo in Cursor.
4. Confirm the repository has the MIT license already.
5. Open `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.
6. Paste the full prompt into Cursor.
7. Let Cursor implement incrementally.

Do not ask Cursor to push.

Expected first generated files:
- `mise.toml`
- `pyproject.toml`
- `src/code_veil_analyzer/*`
- `tests/*`
- README updates

All commands must use mise.
