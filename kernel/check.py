"""HauntEval kernel: Check definition and loading.

Stdlib only. A Check is one testable unit. The kernel does not know
how to judge code or prompts -- each app supplies its own evaluate
function to the Runner. This module only defines and validates checks.
"""

from __future__ import annotations

from dataclasses import dataclass, field

KNOWN_KINDS = {"code", "prompt"}


@dataclass(frozen=True)
class Check:
    """One testable unit.

    id: stable slug, e.g. "pumpkin-off-by-one-01"
    kind: "code" or "prompt"
    input: app-defined payload, JSON-serialisable
    expect: what a pass looks like
    weight: > 0, defaults to 1.0
    slices: named subgroups, e.g. ["off-by-one"], ["jailbreak"]
    """

    id: str
    kind: str
    input: object
    expect: object
    weight: float = 1.0
    slices: list = field(default_factory=list)


def load_checks(data):
    """Validate a list of check dicts and return a list of Check objects.

    Rejects, with the id in the error message:
    - empty id, unknown kind, weight <= 0
    - duplicate ids in the same check set
    """
    checks = []
    seen = set()
    for raw in data:
        check_id = raw.get("id")
        if not check_id or not isinstance(check_id, str):
            raise ValueError(f"check has an empty or missing id: {raw!r}")
        if check_id in seen:
            raise ValueError(f"duplicate check id: {check_id}")
        seen.add(check_id)
        kind = raw.get("kind")
        if kind not in KNOWN_KINDS:
            raise ValueError(f"check {check_id} has unknown kind: {kind!r}")
        weight = raw.get("weight", 1.0)
        if not isinstance(weight, (int, float)) or weight <= 0:
            raise ValueError(f"check {check_id} has invalid weight: {weight!r}")
        checks.append(
            Check(
                id=check_id,
                kind=kind,
                input=raw.get("input"),
                expect=raw.get("expect"),
                weight=float(weight),
                slices=list(raw.get("slices") or []),
            )
        )
    return checks
