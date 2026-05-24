# Heuristics

These are starting heuristics for MVP.
They should be deterministic, explainable, and tested.

## 1. Fake modularity

Signal:
Many small modules/classes exist, but most only delegate to one other object or function.

Possible indicators:

- many files under a directory with very few meaningful lines
- files/classes containing mostly pass-through methods
- repeated names like `Manager`, `Handler`, `Service`, `Processor` without distinct logic

Finding example:

```json
{
  "category": "fake_modularity",
  "severity": "medium",
  "message": "Several modules appear to split orchestration without adding clear responsibility boundaries."
}
```

## 2. Wrapper inflation

Signal:
Repeated wrapper classes/functions add naming layers without meaningful transformation.

Possible indicators:

- many methods return direct calls to similarly named methods
- high ratio of wrappers to logic-bearing functions
- files with mostly one-line delegation functions

## 3. Duplicate intent

Signal:
Different files implement similar concepts with different names.

Possible indicators:

- similar normalized filenames: `report_builder`, `summary_generator`, `result_renderer`
- repeated function names across different modules
- repeated string constants or similar branching structures

## 4. Shallow abstraction

Signal:
Abstractions exist but have only one implementation and no meaningful boundary.

Possible indicators:

- base classes/protocols with one implementation
- interface-like classes with one concrete class
- abstract naming without alternative implementations

## 5. Over-fragmentation

Signal:
The project has many tiny files relative to total logic.

Possible indicators:

- high number of files below 20 non-empty lines
- many directories with only one file
- deep nesting with minimal content

## 6. Architectural camouflage

Signal:
Code uses architecture-like naming but lacks actual separation of concerns.

Possible indicators:

- many files named `adapter`, `service`, `engine`, `orchestrator`, `factory`, `manager`
- repeated generic architecture terms
- architecture terms without clear data flow

## Important

Heuristics should not pretend to be perfect.
They produce review signals, not final judgment.

Every finding should include:

- category
- severity
- confidence
- message
- evidence
- file paths involved if applicable
