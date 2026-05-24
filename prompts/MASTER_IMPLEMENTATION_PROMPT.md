# MASTER IMPLEMENTATION PROMPT — Code Veil Analyzer

You are working in the `code-veil-analyzer` repository.

This repository may already contain an AI execution pack (prompts, rules, skills, context docs).
Your task: generate the complete Python MVP incrementally with local commits.

Do not build everything in one pass.
Do not push.

## Read first

Read before starting:

- `AGENTS.md`
- `.cursor/rules/skill-routing.mdc`
- `.cursor/rules/environment.mdc`
- `.cursor/rules/workflow.mdc`
- `.cursor/rules/phase-gates.mdc`
- `.cursor/rules/code-veil-analyzer.mdc`
- `context/foundation/product.md`
- `context/foundation/mvp-scope.md`
- `context/foundation/architecture.md`
- `context/architecture/architecture.md`
- `context/architecture/heuristics.md`
- `context/foundation/scoring.md`
- `context/foundation/limitations.md`
- `schemas/analysis-report.schema.json`
- `schemas/openai-response.schema.json`
- `context/contracts/ai-response-contract.md`
- `context/testing/testing-plan.md`

## Critical skill routing rule

**Before starting any phase**, the agent must write:

```text
Using skills: <skill-name>, <skill-name>
```

Then read every skill file listed for that phase. Do not start coding until both steps are done.

### All skills (exact paths)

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

Each phase below lists which skills to use and repeats their paths.

## Environment (non-negotiable)

This repo uses `mise`.

Forbidden:

- plain `python`, `pip`, `pytest`, `ruff`, `mypy`
- system Python
- global virtualenv assumptions

Required:

```bash
mise exec -- python -V
mise exec -- python -m pip install -e '.[dev]'
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
```

Or aggregate checks: `mise run check`

## Local-only git

You may create local commits and branches.

You must not push, fetch, pull, create PRs, create tags, create releases, or modify remotes.

Use `.ai/skills/commit-strategy/README.md` before every commit.

Commit verification is part of the phase, not an optional cleanup step.

The agent must not summarize a phase as complete unless the local commit exists.

## Phase gates (mandatory)

Read `.cursor/rules/phase-gates.mdc`.

The repository evolution is part of the deliverable.

The task is not complete unless `git log` shows multiple local commits corresponding to phases.

Do not batch multiple phases before committing.

If git diff is empty during an implementation phase, stop and diagnose instead of continuing.

If you only wrote a plan and did not edit files, the phase failed.

### Hard rules

- implementation phase with empty git diff = **FAILED phase**
- no next phase without local commit (except phases 1 and 15)
- no next phase if checks failed
- no next phase if commit failed
- no next phase if commit verification failed
- no next phase if only planning happened
- implementation phases must modify real repository files

### Strict commit checklist (phases 2–14)

Run in order after each implementation phase.

**Before commit:**

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
# when src/ exists:
mise exec -- mypy src
git status --short
git diff --stat
git diff --name-only
# verify changed files match current phase; do not stage unrelated files
```

**Commit:**

```bash
git add <relevant files only>
git commit -m "<phase commit message>"
```

**After commit:**

```bash
git log --oneline -1
git status --short
# verify the expected commit exists
```

Mise checks may be skipped only when not applicable yet (document why).

**Failure rules:** if `git diff` is empty, stop; if `git commit` fails, stop; if `git log --oneline -1` does not show the expected commit, stop; if working tree contains unexpected files, stop and report; never continue after failed commit verification.

### Good commit messages

- Bootstrap Python package structure
- Add CLI skeleton
- Add repository scanner
- Add deterministic analysis models
- Add maintainability heuristics
- Add deterministic risk scoring
- Add report renderers
- Validate report schema
- Add OpenAI interpretation adapter
- Validate OpenAI responses
- Document CLI workflow

### Bad commit messages

- Update files
- Fix stuff
- Generate project
- AI changes
- Final app
- Big implementation

## Canonical contracts

- Analysis report JSON: `schemas/analysis-report.schema.json`
- OpenAI interpretation JSON: `schemas/openai-response.schema.json`
- Package layout: `src/code_veil/` (see `context/architecture/architecture.md`)
- CLI entry: `code-veil` (Typer app in `src/code_veil/cli.py`)
- AI flag: `--ai` (optional, disabled by default)

## Phase workflow template

Every phase below must start with:

```text
Using skills: <listed skill names>
```

Every **implementation phase** (2–14) must end with the strict commit checklist above.
Do not start the next phase if the current phase failed a gate or commit verification.

Read-only phases (1 and 15) skip commit when diff is empty.

After gates pass:

- run at least one CLI smoke command when CLI exists,
- do not push.

---

## Phase 1 — Inspect repo and license

**Goal:** Confirm starting state; do not overwrite the MIT license or execution pack unintentionally.

**Files likely to change:** none (read-only)

**Skills (read before coding):**

Write: `Using skills: environment-mise, commit-strategy`

| Skill | Path |
|---|---|
| environment-mise | `.ai/skills/environment-mise/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
git status
git log --oneline -5
test -f LICENSE && head -5 LICENSE
ls -la
mise exec -- python -V
```

**Commit:** none
**Phase gate:** Read-only — no commit required; commit verification N/A.

**Success criteria:** License exists; execution pack files are present; mise Python works.

---

## Phase 2 — Bootstrap Python package

**Goal:** Create `pyproject.toml`, `mise.toml`, `src/code_veil/` skeleton, dev dependencies.

**Files likely to change:**

- `pyproject.toml` (from `pyproject.template.toml`)
- `mise.toml`
- `src/code_veil/__init__.py`
- `.gitignore` updates if needed

**Skills (read before coding):**

Write: `Using skills: environment-mise, architecture-review, repo-consistency, commit-strategy`

| Skill | Path |
|---|---|
| environment-mise | `.ai/skills/environment-mise/README.md` |
| architecture-review | `.ai/skills/architecture-review/README.md` |
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- python -m pip install -e '.[dev]'
mise exec -- python -c "import code_veil; print(code_veil.__version__)"
```

**Commit message:** `Bootstrap Python package structure`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Editable install works; package imports; version constant exists.

---

## Phase 3 — Add CLI skeleton

**Goal:** Typer CLI with `analyze` command stub and module execution.

**Files likely to change:**

- `src/code_veil/cli.py`
- `src/code_veil/__main__.py`

**Skills (read before coding):**

Write: `Using skills: architecture-review, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| architecture-review | `.ai/skills/architecture-review/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- code-veil --help
mise exec -- python -m code_veil --help
mise exec -- pytest tests/test_cli.py -q
```

**Commit message:** `Add CLI skeleton with analyze command`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Help works via `mise exec -- code-veil --help` and `mise exec -- python -m code_veil --help`; basic CLI test passes.

---

## Phase 4 — Add repository scanner

**Goal:** Walk target path; collect analyzable source files; skip ignored dirs.

**Files likely to change:**

- `src/code_veil/scanner.py`
- `tests/test_scanner.py` or scanner tests in `tests/test_analyzer.py`

**Skills (read before coding):**

Write: `Using skills: architecture-review, repo-consistency, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| architecture-review | `.ai/skills/architecture-review/README.md` |
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest -q -k scanner
mise exec -- ruff check .
```

**Commit message:** `Add repository scanner with ignore rules`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Scanner skips `.git`, `.venv`, `node_modules`, binaries; returns file summaries.

---

## Phase 5 — Add deterministic analysis model

**Goal:** Pydantic models for findings, summary, and report aligned to `schemas/analysis-report.schema.json`.

**Files likely to change:**

- `src/code_veil/models.py`
- `src/code_veil/analyzer.py` (orchestration stub)

**Skills (read before coding):**

Write: `Using skills: architecture-review, reporting-contracts, repo-consistency, commit-strategy`

| Skill | Path |
|---|---|
| architecture-review | `.ai/skills/architecture-review/README.md` |
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest -q -k model
mise exec -- mypy src
```

**Commit message:** `Add report models and analyzer orchestration`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Report model fields match schema; analyzer wires scanner to empty findings list.

---

## Phase 6 — Add maintainability heuristics

**Goal:** Implement deterministic heuristics for all six categories.

**Files likely to change:**

- `src/code_veil/heuristics/base.py`
- `src/code_veil/heuristics/fake_modularity.py`
- `src/code_veil/heuristics/wrapper_inflation.py`
- `src/code_veil/heuristics/duplicate_intent.py`
- `src/code_veil/heuristics/shallow_abstraction.py`
- `src/code_veil/heuristics/over_fragmentation.py`
- `src/code_veil/heuristics/architectural_camouflage.py`
- `src/code_veil/heuristics/__init__.py`

**Skills (read before coding):**

Write: `Using skills: heuristic-design, deterministic-first, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| heuristic-design | `.ai/skills/heuristic-design/README.md` |
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest -q -k heuristic
mise exec -- mypy src
```

**Commit message:** `Add maintainability illusion heuristics`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Each heuristic returns findings with category, severity, confidence, message, evidence (path + detail).

---

## Phase 7 — Add deterministic scoring

**Goal:** Convert findings to risk_score 0..100 and risk_label (low/medium/high).

**Files likely to change:**

- `src/code_veil/scoring.py`
- `tests/test_scoring.py`

**Skills (read before coding):**

Write: `Using skills: heuristic-design, deterministic-first, reporting-contracts, commit-strategy`

| Skill | Path |
|---|---|
| heuristic-design | `.ai/skills/heuristic-design/README.md` |
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest tests/test_scoring.py -q
```

**Commit message:** `Add deterministic risk scoring`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Score capped at 100; labels follow thresholds in `context/foundation/scoring.md`; tests cover cap and thresholds.

---

## Phase 8 — Add text and JSON reporting

**Goal:** Rich text renderer and JSON renderer; CLI `--format`, `--output`, `--min-severity`.

**Files likely to change:**

- `src/code_veil/renderers/text.py`
- `src/code_veil/renderers/json.py`
- `src/code_veil/cli.py`

**Skills (read before coding):**

Write: `Using skills: reporting-contracts, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- code-veil analyze tests/fixtures/clean_project
mise exec -- code-veil analyze tests/fixtures/clean_project --format json
```

**Commit message:** `Add text and JSON report renderers`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Text output is readable; JSON matches report model; `--output` writes file.

---

## Phase 9 — Add schema validation

**Goal:** Validate JSON output against `schemas/analysis-report.schema.json` in tests and/or renderer.

**Files likely to change:**

- `src/code_veil/renderers/json.py` or validation helper
- `tests/test_json_output.py`

**Skills (read before coding):**

Write: `Using skills: reporting-contracts, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest tests/test_json_output.py -q
```

**Commit message:** `Validate analysis report against JSON schema`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Generated JSON validates against schema; invalid model changes fail tests.

---

## Phase 10 — Add tests and fixtures

**Goal:** Complete test suite and fixture repos per `context/testing/testing-plan.md`.

**Files likely to change:**

- `tests/fixtures/clean_project/*`
- `tests/fixtures/illusion_project/*`
- `tests/test_cli.py`
- `tests/test_analyzer.py`
- `tests/test_heuristics.py`

**Skills (read before coding):**

Write: `Using skills: testing-discipline, heuristic-design, commit-strategy`

| Skill | Path |
|---|---|
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| heuristic-design | `.ai/skills/heuristic-design/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest
mise exec -- code-veil analyze tests/fixtures/clean_project
mise exec -- code-veil analyze tests/fixtures/illusion_project --format json
```

**Commit message:** `Add fixtures and core test suite`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** All tests pass; clean fixture is low risk; illusion fixture is medium or high risk; each heuristic has positive fixture coverage.

---

## Phase 11 — Add optional OpenAI interpretation

**Goal:** Adapter behind `--ai` flag; uses deterministic evidence only; no key does not break analysis.

**Files likely to change:**

- `src/code_veil/ai/adapter.py`
- `src/code_veil/ai/schemas.py`
- `src/code_veil/ai/__init__.py`
- `src/code_veil/cli.py`

**Skills (read before coding):**

Write: `Using skills: deterministic-first, openai-validation, architecture-review, commit-strategy`

| Skill | Path |
|---|---|
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| openai-validation | `.ai/skills/openai-validation/README.md` |
| architecture-review | `.ai/skills/architecture-review/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- code-veil analyze tests/fixtures/illusion_project
mise exec -- code-veil analyze tests/fixtures/illusion_project --ai
mise exec -- pytest -q -k ai
```

**Commit message:** `Add optional OpenAI interpretation adapter`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Without API key, deterministic report still works; `--ai` adds interpretation only when configured; score/label/findings unchanged.

---

## Phase 12 — Add OpenAI response validation

**Goal:** Parse and validate AI JSON against `schemas/openai-response.schema.json`; reject invalid responses safely.

**Files likely to change:**

- `src/code_veil/ai/validator.py`
- `tests/test_ai_validation.py`

**Skills (read before coding):**

Write: `Using skills: openai-validation, deterministic-first, testing-discipline, commit-strategy`

| Skill | Path |
|---|---|
| openai-validation | `.ai/skills/openai-validation/README.md` |
| deterministic-first | `.ai/skills/deterministic-first/README.md` |
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest -q -k "ai or openai"
```

**Commit message:** `Validate OpenAI interpretation responses`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** Invalid JSON rejected; tests use fake client only; no real API calls in tests.

---

## Phase 13 — Update README

**Goal:** Complete README per `context/foundation/readme-requirements.md` and `templates/README.project-template.md`.

**Files likely to change:**

- `README.md`

**Skills (read before coding):**

Write: `Using skills: repo-consistency, reporting-contracts, commit-strategy`

| Skill | Path |
|---|---|
| repo-consistency | `.ai/skills/repo-consistency/README.md` |
| reporting-contracts | `.ai/skills/reporting-contracts/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
# verify README examples match actual CLI
mise exec -- code-veil analyze tests/fixtures/clean_project
```

**Commit message:** `Document CLI usage and analysis workflow`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** README covers purpose, usage, examples, limitations, development commands; all commands use mise.

---

## Phase 14 — Run final checks

**Goal:** CI workflow, quality bar, self-analysis smoke test.

**Files likely to change:**

- `.github/workflows/ci.yml`

**Skills (read before coding):**

Write: `Using skills: testing-discipline, environment-mise, commit-strategy`

| Skill | Path |
|---|---|
| testing-discipline | `.ai/skills/testing-discipline/README.md` |
| environment-mise | `.ai/skills/environment-mise/README.md` |
| commit-strategy | `.ai/skills/commit-strategy/README.md` |

**Commands:**

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
mise exec -- code-veil analyze tests/fixtures/clean_project
mise exec -- code-veil analyze tests/fixtures/illusion_project --format json
mise exec -- code-veil analyze . --format json --output reports/self-analysis.json
```

**Commit message:** `Add CI workflow and final quality checks`
**Phase gate and commit verification:** Required — run strict commit checklist above; stop on empty diff, failed checks, or failed commit; verify `git log --oneline -1` before next phase.

**Success criteria:** All checks pass; CI uses mise or equivalent pinned Python 3.12; self-analysis produces valid JSON.

---

## Phase 15 — Final local-only summary

**Goal:** Report what was built; do not push; do not start new features.

**Files likely to change:** none

**Skills (read before coding):**

Write: `Using skills: safe-refactor`

| Skill | Path |
|---|---|
| safe-refactor | `.ai/skills/safe-refactor/README.md` |

**Commands:**

```bash
mise exec -- pytest
mise exec -- ruff check .
mise exec -- ruff format --check .
mise exec -- mypy src
mise exec -- code-veil --help
git log --oneline
git status
```

**Commit:** none unless fixing a failing check found in this phase
**Phase gate and commit verification:** Read-only summary — commit only if fixing a failing check; verify `git log --oneline -1` if commit created.

**Success criteria:** Working MVP; natural commit history; no unpushed requirement violated.

---

## MVP requirements summary

**CLI:**

```bash
mise exec -- code-veil --help
mise exec -- code-veil analyze PATH
mise exec -- code-veil analyze PATH --format text
mise exec -- code-veil analyze PATH --format json
mise exec -- code-veil analyze PATH --output report.json
mise exec -- code-veil analyze PATH --min-severity medium
mise exec -- code-veil analyze PATH --ai
mise exec -- python -m code_veil analyze PATH
```

**Heuristic categories:** fake_modularity, wrapper_inflation, duplicate_intent, shallow_abstraction, over_fragmentation, architectural_camouflage

**Scoring weights:** see `context/foundation/scoring.md`

**Out of scope:** web UI, Rails, Ruby gem, database, embeddings, GitHub App, PR comments, auto-fix

## Final response

Include:

- skills used per phase (names and `.ai/skills/*/README.md` paths),
- commits created (messages),
- files created/changed,
- commands run,
- test/lint/type results,
- example CLI output summary,
- known limitations from `context/foundation/limitations.md`,
- manual verification commands,
- reminder: do not push.

After implementation, optional follow-ups (separate prompts):

- `prompts/FINAL_SELF_REVIEW_PROMPT.md`
- `prompts/LINKEDIN_POST_GENERATION_PROMPT.md`

**Execution entrypoint:** `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` — do not paste this MASTER file directly unless debugging.

Pre-flight: `prompts/VERIFY_PACK_READY_PROMPT.md`
Recovery: `prompts/RECOVER_FROM_EMPTY_DIFF_PROMPT.md`
Post-MVP: `prompts/FINAL_SELF_REVIEW_PROMPT.md`
