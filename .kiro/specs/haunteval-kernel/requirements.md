# HauntEval Kernel — Requirements (Spec 1, EARS format)

## Introduction
The HauntEval kernel is the shared, stdlib-only core that both proof
apps use. A check is a small spec. The kernel loads checks, runs them
deterministically, scores them, and emits a report card. No network,
no API keys, no login.

## Glossary
- **Check**: one testable unit. Fields: id, kind, input, expect, weight.
- **Runner**: executes checks in a seeded, deterministic order.
- **Scorer**: computes pass rate, weighted score, per-check verdicts,
  and per-slice breakdowns. Scores are always in [0, 1].
- **Report**: JSON + HTML card produced from the same scored data.
- **Slice**: a named subgroup of checks, e.g. a failure category or
  a fairness group. Used for per-slice breakdowns.
- **Model card**: the one-page statement in the report saying what
  was tested and what the report cannot claim.

## Requirements

### REQ-K1 — Check definition
- WHEN a check is defined, THE SYSTEM SHALL accept id, kind, input,
  expect, and weight.
- WHEN weight is missing, THE SYSTEM SHALL default it to 1.0.
- WHEN id is duplicated in a check set, THE SYSTEM SHALL reject the
  set with a clear error naming the duplicate id.
- WHEN a check has an empty id or an unknown kind, THE SYSTEM SHALL
  reject it with a clear error.

### REQ-K2 — Deterministic runner
- WHEN the Runner runs a check set with a given seed, THE SYSTEM
  SHALL produce identical results on every re-run with the same
  checks and seed.
- WHEN no seed is given, THE SYSTEM SHALL use seed 0.
- THE SYSTEM SHALL NOT make network calls during a run.
- THE SYSTEM SHALL NOT use unseeded randomness during a run.

### REQ-K3 — Scoring
- WHEN scoring completes, THE SYSTEM SHALL report pass_rate and
  weighted_score, both in [0, 1].
- WHEN a check passes, THE SYSTEM SHALL record verdict "pass" with
  its weight counted toward the score.
- WHEN a check fails, THE SYSTEM SHALL record verdict "fail" and
  keep the check in the report, not drop it.
- WHEN the check set is empty, THE SYSTEM SHALL return pass_rate 0,
  weighted_score 0, and zero per-check verdicts, without crashing.
- WHEN slices are present, THE SYSTEM SHALL report a per-slice
  pass rate for each slice.

### REQ-K4 — Report
- WHEN a run finishes, THE SYSTEM SHALL emit a report as JSON and
  as an HTML card, from the same scored data.
- THE JSON and HTML SHALL agree on pass_rate, weighted_score,
  per-check verdicts, and slices.
- THE REPORT SHALL include a model card stating what was tested,
  how many checks ran, and what the report cannot claim.
- THE REPORT SHALL list failed checks in a "Hall of Failed Checks"
  section, so a user can see every failure, not just a headline number.

### REQ-K5 — Stdlib-only kernel
- THE KERNEL SHALL import only the Python standard library.
- WHEN a kernel file needs a non-stdlib import, THE CHANGE SHALL be
  rejected and the code moved to apps/ or server/ instead.
- THE KERNEL SHALL run with no pip install beyond the test tools.

### REQ-K6 — No secrets, no invented numbers
- THE KERNEL SHALL NOT read API keys, tokens, or environment secrets.
- THE REPORT SHALL contain only numbers computed from the checks
  actually run in that run. No hard-coded pass rates.
