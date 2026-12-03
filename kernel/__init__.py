"""HauntEval kernel: stdlib-only deterministic evaluation core."""

from .check import Check, load_checks
from .report import build_report, to_html, to_json
from .runner import Runner
from .scorer import score, slice_breakdown

__all__ = [
    "Check",
    "Runner",
    "build_report",
    "load_checks",
    "score",
    "slice_breakdown",
    "to_html",
    "to_json",
]
