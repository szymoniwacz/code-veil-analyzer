# VERIFY PACK READY PROMPT

Run **before** starting MVP implementation.

This is a **read-only audit**. Do not build the application. Do not create commits. Do not push.

Goal: confirm the AI execution pack is complete enough for reliable phase-by-phase generation.

## Output format

Return a checklist with **PASS / FAIL** per item and a short note for each FAIL.

End with:

- **VERDICT:** READY or NOT READY
- **blockers:** list of must-fix items before implementation
- **warnings:** non-blocking gaps

If NOT READY, stop. Do not implement.

---

## 1. Core entry files exist

Verify these files exist and are non-empty:

- `AGENTS.md`
- `README.md`
- `mise.toml`
- `prompts/MASTER_IMPLEMENTATION_PROMPT.md`
- `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md`
- `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md`
- `prompts/FINAL_SELF_REVIEW_PROMPT.md`
- `.cursor/rules/skill-routing.mdc`
- `.cursor/rules/workflow.mdc`
- `.cursor/rules/phase-gates.mdc`
- `.cursor/rules/environment.mdc`
- `.cursor/rules/code-veil-analyzer.mdc`

## 2. Skill directories exist

Verify each skill README exists:

| Skill | Path |
|---|---|
| environment-mise | `.ai/skills/environment-mise/README.md` |
| architecture-review | `.ai/skills/architecture-review/README.md` |
| heuristic-design | `.ai/skills/heuristic-design/README.md` |
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| openai-validation | `.ai/skills/openai-validation/README.md` |
| safe-refactor | `.ai/skills/safe-refactor/README.md` |

## 3. Context and schema files exist

- `context/foundation/product.md`
- `context/foundation/mvp-scope.md`
- `context/foundation/architecture.md`
- `context/foundation/scoring.md`
- `context/foundation/limitations.md`
- `context/foundation/quality-bar.md`
- `context/architecture/architecture.md`
- `context/architecture/heuristics.md`
- `context/testing/testing-plan.md`
- `context/contracts/ai-response-contract.md`
- `schemas/analysis-report.schema.json`
- `schemas/openai-response.schema.json`

## 4. mise.toml configuration

Verify:

- `mise.toml` exists,
- Python is pinned to **3.12**,
- local `.venv` is configured,
- if tasks exist, they do not bypass the mise-managed environment (tasks run via `mise run`, not system Python).

## 5. Implementation phases in MASTER prompt

For **each** phase (1–15) in `prompts/MASTER_IMPLEMENTATION_PROMPT.md`, verify the section includes:

| Required element | Phases |
|---|---|
| **Skills** (`Using skills:` + path table) | all |
| **Files likely to change** | all |
| **mise commands** (in Commands or checklist) | all |
| **Phase gate / commit checklist** reference | 2–14 |
| **Commit message** | 2–14 (or explicit "Commit: none" for read-only) |

Report any phase missing required elements.

## 6. Forbidden plain command examples

Search `prompts/`, `.cursor/rules/`, `AGENTS.md`, `.ai/skills/*/README.md`, and `context/foundation/`, `context/testing/`, `context/contracts/` for executable examples that use plain:

- `python ...` (without `mise exec --`)
- `pip ...` (without `mise exec -- python -m pip`)
- `pytest` (without `mise exec --` or `mise run`)
- `ruff` (without `mise exec --` or `mise run`)
- `mypy` (without `mise exec --` or `mise run`)
- `code-veil` (without `mise exec --`)

**Ignore** prose that names tools (e.g. "pytest for tests") and forbidden lists that document what not to do.

Report any remaining forbidden **executable** examples.

## 7. Local-only git rules

Verify these exist and are consistent:

- `AGENTS.md` — no push/fetch/pull/PR/tags,
- `.cursor/rules/phase-gates.mdc` — commit required per implementation phase,
- `.cursor/rules/workflow.mdc` — incremental milestones,
- `.ai/skills/commit-strategy/README.md` — strict commit checklist.

## 8. OpenAI boundary

Verify:

- `--ai` is optional and off by default (in master prompt / mvp scope),
- deterministic score is not overridden by AI,
- `schemas/openai-response.schema.json` exists,
- `context/contracts/ai-response-contract.md` requires schema validation,
- tests must use fake clients (no real API in pytest),
- OpenAI phases (11–12) are separate from core deterministic phases.

## 9. Self-review separation

Verify:

- `prompts/FINAL_SELF_REVIEW_PROMPT.md` exists,
- it explicitly forbids code changes, commits, and push,
- `PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` routes self-review **after** implementation, not during.

## 10. Orchestration prompts

Verify only these six prompts exist (no duplicate execution entrypoints):

- `MASTER_IMPLEMENTATION_PROMPT.md` — specification only,
- `PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` — build entrypoint,
- `VERIFY_PACK_READY_PROMPT.md` — pre-flight check,
- `RECOVER_FROM_EMPTY_DIFF_PROMPT.md` — empty-diff recovery,
- `FINAL_SELF_REVIEW_PROMPT.md` — post-MVP review,
- `LINKEDIN_POST_GENERATION_PROMPT.md` — optional post ideas.

Verify removed prompts are absent: `ONE_SHOT_CURSOR_PROMPT.md`, `START_IMPLEMENTATION_PROMPT.md`, `CURSOR_RESUME_PROMPT.md`, `EXECUTE_PHASE_PROMPT.md`, `README_REWRITE_GUARD_PROMPT.md`.

## Commands for verification (read-only)

```bash
pwd
git status --short
git log --oneline -5
test -f mise.toml && grep -E 'python|venv' mise.toml
find .ai/skills -name README.md | sort
grep -n '^## Phase ' prompts/MASTER_IMPLEMENTATION_PROMPT.md
```

Do not run `mise exec -- python -m pip install` or build steps. This prompt verifies the pack only.

## After verification

- If **READY:** tell the user to paste `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` to start implementation.
- If **NOT READY:** list blockers; do not start building.
