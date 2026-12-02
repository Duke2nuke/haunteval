# HauntEval — Product Steering

## What HauntEval is
HauntEval is a tiny, deterministic evaluation skeleton for AI behaviour.
One kernel, two proof apps. No API keys, no network, no login at runtime.

## The problem
Students shipping LLM apps have no cheap, honest way to measure whether
their agent or guardrail works. They vibe-check by hand. Existing eval
tools need API keys, cloud accounts and setup.

## The audience
1. CS students preparing for debugging interviews and placement tests.
   They need short, scored bug-hunt practice with an explanation, not
   just "right / wrong".
2. Students building LLM apps who have no eval harness. They need a
   before/after number for a guardrail, per category, with a fairness
   slice, on data they can inspect.

## The product promise
- A check is a small YAML/JSON spec: name, input, expect, scoring.
- The kernel loads checks, runs them deterministically (seeded, no
  network, no API keys), and emits a scored report card: pass rate,
  per-check verdicts, fairness slices, and a one-page "model card"
  stating what was tested and what it cannot claim.
- The spooky theme is functional, not decoration: ghosts are failed
  checks that "rise", the graveyard is the Hall of Failed Checks.
  If a spooky element does not help a user understand a result, cut it.

## What HauntEval is NOT
- Not a hosted eval service. No accounts, no billing, no cloud.
- Not a claim about real-world models. All demo data is seeded and
  labelled synthetic. The report card must state its limits.
- Not a reuse of earlier work. No code is copied from Gemma, Drift
  Watch, Guardrail-Lab or any earlier project. Only skills transfer.

## Success criteria for this hackathon
- One kernel, two working apps, both usable from the live URL with
  zero login.
- Every claim in the demo is measured live on screen, not asserted.
- The repo proves Kiro use honestly: specs, steering, hooks, MCP,
  a custom agent, property tests, and a real credit/count log.
