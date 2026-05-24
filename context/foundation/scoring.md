# Scoring

Before changing scoring, use:

- `.ai/skills/heuristic-design/README.md`
- `.ai/skills/deterministic-first/README.md`

Score range: 0–100 (integer, capped).

## Category weights (maximum contribution)

| Category | Max points |
|---|---|
| fake_modularity | 25 |
| wrapper_inflation | 20 |
| duplicate_intent | 20 |
| shallow_abstraction | 15 |
| over_fragmentation | 10 |
| architectural_camouflage | 10 |

Total theoretical max exceeds 100; cap final score at 100.

## Risk labels

| Score | Label |
|---|---|
| 0–29 | low |
| 30–69 | medium |
| 70–100 | high |

Scoring must be deterministic and tested.
OpenAI must not control the score or label.
