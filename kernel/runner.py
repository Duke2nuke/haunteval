"""HauntEval kernel: deterministic Runner.

Stdlib only. Runs a check set with an app-supplied evaluate function,
one verdict per check, in input order. Same checks + same seed =
identical results on every re-run. No network, no unseeded randomness.
"""

from __future__ import annotations

import random


class Runner:
    """Seeded, deterministic check runner."""

    def __init__(self, seed=0):
        self.seed = seed
        # Kept for apps that need a seeded draw; the kernel itself
        # never draws unseeded randomness.
        self._rng = random.Random(seed)

    @property
    def rng(self):
        """The seeded RNG, for app use only. Never replace with random."""
        return self._rng

    def run(self, checks, evaluate):
        """Run checks with evaluate(check) -> bool or (bool, detail str).

        Returns a list of result dicts, in input order, one per check.
        """
        results = []
        for check in checks:
            outcome = evaluate(check)
            if isinstance(outcome, tuple):
                passed, detail = outcome
            else:
                passed, detail = bool(outcome), ""
            if not detail:
                detail = "pass" if passed else "fail"
            results.append(
                {
                    "id": check.id,
                    "verdict": "pass" if passed else "fail",
                    "weight": check.weight,
                    "detail": detail,
                    "slices": list(check.slices),
                }
            )
        return results
