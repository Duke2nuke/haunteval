"""HauntEval kernel unit tests — 6 tests, Spec 1 (REQ-K1 to REQ-K6)."""

import json

from kernel import build_report, load_checks, to_html, to_json
from kernel.runner import Runner
from kernel.scorer import score


def _sample_checks():
    return load_checks(
        [
            {"id": "a-01", "kind": "code", "input": 1, "expect": 1, "slices": ["x"]},
            {"id": "a-02", "kind": "prompt", "input": "hi", "expect": "hi", "weight": 2.0, "slices": ["x", "y"]},
            {"id": "a-03", "kind": "code", "input": 2, "expect": 3, "slices": ["y"]},
        ]
    )


def _evaluate(check):
    # Pass when input == expect, the simplest honest evaluator.
    return check.input == check.expect


def test_load_validation():
    checks = _sample_checks()
    assert len(checks) == 3
    assert checks[0].weight == 1.0
    assert checks[1].weight == 2.0


def test_duplicate_id_rejected():
    try:
        load_checks(
            [
                {"id": "dup", "kind": "code", "input": 1, "expect": 1},
                {"id": "dup", "kind": "code", "input": 1, "expect": 1},
            ]
        )
    except ValueError as exc:
        assert "dup" in str(exc)
    else:
        raise AssertionError("duplicate id was not rejected")


def test_deterministic_rerun():
    checks = _sample_checks()
    first = Runner(seed=0).run(checks, _evaluate)
    second = Runner(seed=0).run(checks, _evaluate)
    assert first == second
    assert [r["id"] for r in first] == ["a-01", "a-02", "a-03"]


def test_scoring_bounds():
    checks = _sample_checks()
    results = Runner(seed=0).run(checks, _evaluate)
    scored = score(results)
    assert 0.0 <= scored["pass_rate"] <= 1.0
    assert 0.0 <= scored["weighted_score"] <= 1.0
    assert scored["passed"] == 2
    assert scored["total"] == 3


def test_empty_check_set():
    results = Runner(seed=0).run([], _evaluate)
    scored = score(results)
    assert scored == {"pass_rate": 0.0, "weighted_score": 0.0, "total": 0, "passed": 0, "failed": 0}
    report = build_report(results, seed=0, what_was_tested="nothing", cannot_claim="nothing")
    assert report["per_check"] == []
    assert report["slices"] == {}


def test_json_html_agreement():
    checks = _sample_checks()
    results = Runner(seed=0).run(checks, _evaluate)
    report = build_report(
        results, seed=0, what_was_tested="sample checks", cannot_claim="real-world behaviour"
    )
    parsed = json.loads(to_json(report))
    assert parsed["pass_rate"] == report["pass_rate"]
    assert parsed["weighted_score"] == report["weighted_score"]
    assert parsed["passed"] == report["passed"]
    html_out = to_html(report)
    assert "67%" in html_out  # 2/3 pass rate, shown as a percentage
    assert "a-03" in html_out  # the failed check appears in the Hall
    assert "Hall of Failed Checks" in html_out
