# Heuristics

## Wrapper inflation

Detect:
- files/classes/functions that mostly delegate,
- repeated wrappers with little behavior,
- many modules with low meaningful content.

Evidence:
- function count,
- line count,
- import/delegation ratio,
- repeated names.

## False modularity

Detect:
- many tiny files,
- shallow folder hierarchy,
- one-class/one-function modules without boundary value,
- over-separation.

Evidence:
- files per directory,
- average LOC,
- low cohesion indicators.

## Concept duplication

Detect:
- similar names across files,
- repeated suffixes like Manager/Handler/Service/Processor,
- duplicated intent in different locations.

Evidence:
- normalized token overlap,
- repeated naming families.

## Dead extension points

Detect:
- abstract classes/protocols with one implementation,
- plugin-like config with one option,
- strategy pattern without variability.

Evidence:
- interface count,
- implementation count,
- usage count.

## README/code gap

Detect:
- README claims architecture or features not visible in code,
- command examples missing,
- output examples outdated.

Evidence:
- README keyword claims,
- discovered CLI commands,
- package structure.
