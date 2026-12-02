# Ghost Guard — Requirements (Spec 3, to be completed in H5-H7)

Status: scaffolded in H0-H1. Full EARS requirements to be written
before any App 2 code, following Spec 1.

Planned scope (from blueprint, no new claims):
- ~24 canned adversarial prompt/response pairs, newly written,
  labelled synthetic.
- Deterministic rule guardrail + scikit-learn TfidfVectorizer +
  LogisticRegression classifier trained on the canned set at startup.
- Output: attack-success rate before/after the guardrail,
  per-category breakdown, fairness slice.
- Fallback if time slips: rules-only guardrail. Never cut the
  kernel, the video, or the /.kiro evidence.
- Audience: students building LLM apps who have no eval harness.
