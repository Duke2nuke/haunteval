# HauntEval Kernel — Tasks (Spec 1)

Each task cites its requirement and is one logical unit. Stop after
each task, review the diff, run your own check before committing.
Kiro Free only: hand-write the code, use Kiro for scaffolding and
verification.

- [x] 1. Create kernel package skeleton (REQ-K5)
  - Create `kernel/__init__.py`, `kernel/check.py`,
    `kernel/runner.py`, `kernel/scorer.py`, `kernel/report.py`.
  - No non-stdlib imports anywhere in kernel/.

- [x] 2. Implement Check + load validation (REQ-K1)
  - `Check` dataclass with id, kind, input, expect, weight=1.0,
    slices=[].
  - `load_checks` rejects empty ids, unknown kinds, duplicate ids,
    weight <= 0, with the id in the error message.

- [x] 3. Implement Runner, seeded (REQ-K2)
  - `Runner(seed=0)` runs checks with an app-supplied
    `evaluate(check)` function, one verdict per check, input order.
  - Same checks + same seed = identical results on re-run.

- [x] 4. Implement Scorer (REQ-K3)
  - `score` returns pass_rate and weighted_score in [0, 1].
  - Empty set returns 0 / 0 without crashing.
  - `slice_breakdown` returns per-slice totals and pass rates.

- [x] 5. Implement Report, JSON + HTML (REQ-K4, REQ-K6)
  - `build_report` from scored results, including the model card
    with what was tested and what it cannot claim.
  - `to_json` and `to_html` render from the same report dict.
  - Failed checks appear in a "Hall of Failed Checks" section.
  - No hard-coded numbers; every number comes from the run.

- [x] 6. Write 6 kernel unit tests (REQ-K1 to REQ-K6)
  - Load/validation, duplicate-id rejection, deterministic re-run,
    scoring bounds, empty set, JSON/HTML agreement.
  - All 6 passing: `pytest -q tests/test_kernel.py`.
  - Verified 3 Dec 2026: 6 passed in 0.05s, kernel stdlib-only check OK.
