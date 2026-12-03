"""HauntEval kernel: report (JSON + HTML card).

Stdlib only. Both renderers read from the same report dict built by
build_report, so JSON and HTML can never disagree on headline numbers.
No hard-coded numbers; every number comes from the run.
"""

from __future__ import annotations

import html
import json

from .scorer import score, slice_breakdown


def build_report(results, seed, what_was_tested, cannot_claim):
    """Build the report dict from scored Runner results."""
    scored = score(results)
    return {
        "pass_rate": scored["pass_rate"],
        "weighted_score": scored["weighted_score"],
        "total": scored["total"],
        "passed": scored["passed"],
        "failed": scored["failed"],
        "per_check": list(results),
        "slices": slice_breakdown(results),
        "model_card": {
            "what_was_tested": what_was_tested,
            "checks_run": scored["total"],
            "seed": seed,
            "cannot_claim": cannot_claim,
        },
    }


def to_json(report):
    """Render the report as JSON. Keys sorted for determinism."""
    return json.dumps(report, indent=2, sort_keys=True)


def to_html(report):
    """Render the report as a single self-contained HTML card."""
    esc = html.escape
    rows = "".join(
        f"<tr><td>{esc(str(c['id']))}</td>"
        f"<td>{esc(str(c['verdict']))}</td>"
        f"<td>{esc(str(c['detail']))}</td></tr>"
        for c in report["per_check"]
    )
    failed = [c for c in report["per_check"] if c["verdict"] == "fail"]
    hall = "".join(f"<li>{esc(str(c['id']))}: {esc(str(c['detail']))}</li>" for c in failed)
    slices = "".join(
        f"<li>{esc(name)}: {data['passed']}/{data['total']} "
        f"({data['pass_rate']:.0%})</li>"
        for name, data in sorted(report["slices"].items())
    )
    card = report["model_card"]
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<title>HauntEval report card</title></head><body>"
        "<h1>HauntEval report card</h1>"
        f"<p>Pass rate: {report['pass_rate']:.0%}</p>"
        f"<p>Weighted score: {report['weighted_score']:.0%}</p>"
        f"<p>Passed: {report['passed']} / {report['total']}</p>"
        "<h2>Per-check verdicts</h2>"
        "<table><tr><th>Check</th><th>Verdict</th><th>Detail</th></tr>"
        f"{rows}</table>"
        "<h2>Hall of Failed Checks</h2>"
        f"<ul>{hall}</ul>" if hall else "<h2>Hall of Failed Checks</h2><p>None. No ghosts rose.</p>"
        "<h2>Slices</h2>"
        f"<ul>{slices}</ul>"
        "<h2>Model card</h2>"
        f"<p>What was tested: {esc(str(card['what_was_tested']))}</p>"
        f"<p>Checks run: {card['checks_run']}, seed: {card['seed']}</p>"
        f"<p>Cannot claim: {esc(str(card['cannot_claim']))}</p>"
        "</body></html>"
    )
