# Install this pack in an existing repository

1. Unzip or copy this pack into the root of `code-veil-analyzer`.
2. Open the repo in Cursor.
3. Confirm the repository has the MIT license already.
4. Open `prompts/MASTER_IMPLEMENTATION_PROMPT.md`.
5. Paste the full prompt into Cursor.
6. Let Cursor implement incrementally with local commits.

Do not ask Cursor to push.

## Expected generated layout

- `mise.toml`
- `pyproject.toml` (from `pyproject.template.toml`)
- `src/code_veil/*`
- `tests/*` and `tests/fixtures/*`
- `schemas/` (already in pack; used by generated app)
- `.github/workflows/ci.yml`
- README updates

## Commands (after generation)

All commands must use mise:

```bash
mise exec -- python -m pip install -e '.[dev]'
mise exec -- pytest
mise exec -- code-veil analyze .
```
