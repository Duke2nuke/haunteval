# HauntEval Kernel — Design (Spec 1)

## Overview
A small, stdlib-only pipeline with four stages, each testable alone:

```
Check -> Runner (seeded) -> Scorer -> Report (JSON + HTML)
```

Both apps feed checks into the same pipeline and read the same
report shape. App code never re-implements scoring.

## Data model

### Check
```python
Check(
    id: str,          # stable slug, e.g. "pumpkin-off-by-one-01"
    kind: str,        # e.g. "code" or "prompt"
    input: object,    # app-defined payload, JSON-serialisable
    expect: object,   # what a pass looks like
    weight: float = 1.0,
    slices: list[str] = [],  # e.g. ["off-by-one"], ["jailbreak"]
)
```

Validation on load: non-empty unique id, known kind, weight > 0.
Duplicate or invalid checks fail fast with the id in the error.

### Run result (per check)
```python
{
    "id": str,
    "verdict": "pass" | "fail",
    "weight": float,
    "detail": str,      # short, human-readable reason
    "slices": list[str],
}
```

### Report
```python
{
    "pass_rate": float,        # in [0, 1]
    "weighted_score": float,   # in [0, 1]
    "total": int,
    "passed": int,
    "failed": int,
    "per_check": list[Run result],
    "slices": {name: {"total": int, "passed": int, "pass_rate": float}},
    "model_card": {
        "what_was_tested": str,
        "checks_run": int,
        "seed": int,
        "cannot_claim": str,
    },
}
```

## Components

### kernel/check.py
- `Check` dataclass, `load_checks(data)` validation.
- Pure, no I/O, no network.

### kernel/runner.py
- `Runner(seed=0)` — holds the seed, runs a list of checks with an
  app-supplied `evaluate(check) -> bool` function.
- The kernel does NOT know how to judge code or prompts. Each app
  supplies its own `evaluate`. The kernel only guarantees order,
  seeding, and that every check produces exactly one verdict.
- Re-running the same checks with the same seed gives identical
  per-check verdicts, in the same order.

### kernel/scorer.py
- `score(results)` — pass_rate = passed / total (0 if total is 0),
  weighted_score = passed weight / total weight (0 if total is 0).
- `slice_breakdown(results)` — per-slice totals and pass rates.
- Pure functions, covered by property tests.

### kernel/report.py
- `build_report(results, seed, what_was_tested, cannot_claim)`
  returns the report dict above.
- `to_json(report)` and `to_html(report)` render from that dict.
  HTML is a single self-contained card; it must not recompute scores.

## Determinism
- Seed defaults to 0. The seed is recorded in the report.
- No `random` without the seeded instance, no `time`, no network,
  no dict-order dependence in output (per-check list is in input order).

## Testing strategy
- 6 unit tests for the kernel core (H1-H3): load/validation,
  duplicate-id rejection, deterministic re-run, scoring bounds,
  empty set, JSON/HTML agreement.
- Property tests (H9-H11, hypothesis): score always in [0, 1];
  deterministic re-runs identical; empty check-set handled;
  HTML and JSON agree on headline numbers for arbitrary valid
  check sets.
