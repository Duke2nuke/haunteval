"""HauntEval kernel: scoring.

Stdlib only, pure functions. Scores are always in [0, 1].
An empty check set returns 0 / 0 without crashing.
"""

from __future__ import annotations


def score(results):
    """Score a list of Runner result dicts.

    Returns pass_rate, weighted_score, total, passed, failed.
    """
    total = len(results)
    passed = sum(1 for r in results if r["verdict"] == "pass")
    total_weight = sum(r["weight"] for r in results)
    passed_weight = sum(r["weight"] for r in results if r["verdict"] == "pass")
    return {
        "pass_rate": (passed / total) if total else 0.0,
        "weighted_score": (passed_weight / total_weight) if total_weight else 0.0,
        "total": total,
        "passed": passed,
        "failed": total - passed,
    }


def slice_breakdown(results):
    """Per-slice totals and pass rates, keyed by slice name."""
    slices = {}
    for result in results:
        for name in result.get("slices") or []:
            entry = slices.setdefault(name, {"total": 0, "passed": 0})
            entry["total"] += 1
            if result["verdict"] == "pass":
                entry["passed"] += 1
    for entry in slices.values():
        entry["pass_rate"] = (
            entry["passed"] / entry["total"] if entry["total"] else 0.0
        )
    return slices
