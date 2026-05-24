# Roadmap

Implementation follows `prompts/MASTER_IMPLEMENTATION_PROMPT.md` in 15 phases.
Each phase lists skills, mise checks, and a local commit.

| Phase | Goal | Skills |
|---|---|---|
| 1 | Inspect repo and license | environment-mise, commit-strategy |
| 2 | Bootstrap Python package | environment-mise, architecture-review, repo-consistency, commit-strategy |
| 3 | CLI skeleton | architecture-review, testing-discipline, commit-strategy |
| 4 | Repository scanner | architecture-review, repo-consistency, testing-discipline, commit-strategy |
| 5 | Deterministic analysis model | architecture-review, reporting-contracts, repo-consistency, commit-strategy |
| 6 | Maintainability heuristics | heuristic-design, deterministic-first, testing-discipline, commit-strategy |
| 7 | Deterministic scoring | heuristic-design, deterministic-first, reporting-contracts, commit-strategy |
| 8 | Text and JSON reporting | reporting-contracts, testing-discipline, commit-strategy |
| 9 | Schema validation | reporting-contracts, testing-discipline, commit-strategy |
| 10 | Tests and fixtures | testing-discipline, heuristic-design, commit-strategy |
| 11 | Optional OpenAI interpretation | deterministic-first, openai-validation, architecture-review, commit-strategy |
| 12 | OpenAI response validation | openai-validation, deterministic-first, testing-discipline, commit-strategy |
| 13 | README | repo-consistency, reporting-contracts, commit-strategy |
| 14 | Final checks and CI | testing-discipline, environment-mise, commit-strategy |
| 15 | Local-only summary | safe-refactor (read-only) |

## Post-MVP (not in first generation pass)

- language-specific heuristics beyond Python,
- configurable ignore patterns,
- SARIF or IDE integration,
- richer evidence linking,
- calibration against real-world repos.

Re-paste `prompts/PHASE_BY_PHASE_IMPLEMENTATION_PROMPT.md` if generation stops mid-roadmap.
