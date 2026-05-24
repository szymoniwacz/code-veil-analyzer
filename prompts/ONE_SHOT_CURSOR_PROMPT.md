# ONE SHOT CURSOR PROMPT — Generate complete Code Veil Analyzer MVP

You are working in an empty GitHub repository named `code-veil-analyzer`.
The repository already exists and has an MIT license.

Your task: generate the complete MVP project from scratch.

Use the files in this AI/context pack as the source of truth:

- `AGENTS.md`
- `.cursor/rules/code-veil-analyzer.mdc`
- `context/foundation/product.md`
- `context/foundation/mvp-scope.md`
- `context/foundation/readme-requirements.md`
- `context/architecture/architecture.md`
- `context/architecture/heuristics.md`
- `context/contracts/report.schema.json`
- `context/contracts/ai-response-contract.md`
- `context/testing/testing-plan.md`

## Important project framing

Build Code Veil Analyzer as a Python CLI tool that detects hidden architectural risk and maintainability illusions in codebases.

This is not a linter.
This is not a formatter.
This is not a chatbot.
This is not a generic AI wrapper.

The core must be deterministic-first.
Optional OpenAI interpretation can exist only as a validated, separate layer.
The CLI must fully work without OpenAI.

## Required stack

Use Python 3.11+.

Use:

- Typer for CLI
- Pydantic for report schemas
- Rich for text output
- Pytest for tests
- Ruff for linting/formatting
- pyproject.toml

Optional:

- OpenAI SDK only if you implement `--ai`

## Required CLI

Implement:

```bash
code-veil analyze PATH
code-veil analyze PATH --format text
code-veil analyze PATH --format json
code-veil analyze PATH --output report.json
code-veil analyze PATH --min-severity medium
code-veil analyze PATH --ai
```

Also make module execution work:

```bash
python -m code_veil --help
python -m code_veil analyze PATH
```

## Required architecture

Use this approximate layout:

```text
code_veil/
  __init__.py
  __main__.py
  cli.py
  analyzer.py
  scanner.py
  scoring.py
  models.py
  renderers/
    __init__.py
    text.py
    json.py
  heuristics/
    __init__.py
    base.py
    fake_modularity.py
    wrapper_inflation.py
    duplicate_intent.py
    shallow_abstraction.py
    over_fragmentation.py
    architectural_camouflage.py
  ai/
    __init__.py
    adapter.py
    schemas.py
    validator.py

tests/
  fixtures/
    clean_project/
    illusion_project/
  test_cli.py
  test_analyzer.py
  test_scoring.py
  test_json_output.py
  test_heuristics.py
```

You may adjust if justified, but keep responsibilities clean.

## Required heuristic categories

Implement deterministic heuristics for:

- fake_modularity
- wrapper_inflation
- duplicate_intent
- shallow_abstraction
- architectural_camouflage
- over_fragmentation

Each finding must include:

- category
- severity: low / medium / high
- confidence: 0..1
- message
- evidence list with path and detail

## Required scoring

Implement risk score 0..100.

Suggested weighting:

- fake_modularity up to 25
- wrapper_inflation up to 20
- duplicate_intent up to 20
- shallow_abstraction up to 15
- over_fragmentation up to 10
- architectural_camouflage up to 10

Cap score at 100.

Risk labels:

- 0-29 low
- 30-69 medium
- 70-100 high

Scoring must be deterministic and tested.

## Required JSON report

Follow `context/contracts/report.schema.json`.

The report must include:

- tool: `code-veil-analyzer`
- version
- analyzed_path
- summary
- risk_score
- risk_label
- findings
- optional ai_interpretation

## Optional AI mode

Implement `--ai` if possible within MVP without bloating the project.

Rules:

- OpenAI is optional.
- No API key must not break normal analysis.
- AI cannot change deterministic score, label, or findings.
- AI can only add `ai_interpretation`.
- AI response must be strict JSON and validated.
- Invalid AI output must be rejected safely.

If you decide not to implement real OpenAI in MVP, still create the adapter boundary and document it as planned.

## Required tests

Add pytest tests for:

- CLI help
- CLI analyze clean fixture
- CLI analyze illusion fixture
- JSON output validity
- output file writing
- score is 0..100
- clean fixture is low risk
- illusion fixture is medium or high risk
- each heuristic can produce a finding from fixture data
- ignored directories are skipped
- min severity filter works
- AI mode without key is safe, if implemented
- invalid AI response validation, if implemented

## Required README

Write a complete README with:

- concise project description
- why it exists
- what it detects
- what it does not do
- installation
- usage
- sample text output
- sample JSON output
- risk score explanation
- finding categories
- optional AI interpretation description
- development commands
- test commands
- limitations
- roadmap

Do not write marketing fluff.
Keep it senior and practical.

## Required CI

Add GitHub Actions workflow that runs:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

## Required commits

Create meaningful commits as you work.

Suggested commits:

1. Initialize Python CLI package
2. Add repository scanning and report models
3. Add maintainability illusion heuristics
4. Add scoring and report renderers
5. Add tests and fixtures
6. Add README and CI
7. Add optional AI interpretation layer

Do not create one giant commit.
Do not leave the repository in a failing state.

## Required validation commands

At the end, run:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m code_veil --help
python -m code_veil analyze tests/fixtures/clean_project
python -m code_veil analyze tests/fixtures/illusion_project --format json
```

## Final response

When done, report:

- files created/changed
- commits created
- test result
- lint result
- example CLI output summary
- known limitations
- one recommended next step

Build the complete MVP now.

## LOCAL-ONLY GIT RULES

All work must remain local.

You may:
- create local commits,
- create local branches if needed,
- run tests and linting locally.

You must NOT:
- push to GitHub,
- create pull requests,
- publish releases,
- create tags,
- modify remote settings,
- run git push,
- run gh pr create,
- run gh release create,
- run any command that sends code to a remote service.

Allowed git commands:
- git status
- git diff
- git add
- git commit
- git log
- git branch
- git checkout
- git restore

Forbidden git commands:
- git push
- git pull --rebase
- git fetch
- git remote set-url
- gh pr create
- gh repo
- gh release
