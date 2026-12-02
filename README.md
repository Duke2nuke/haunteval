# HauntEval

A tiny, deterministic evaluation skeleton for AI behaviour — one kernel,
two proof apps. Built for Kiroween 2026, Category: Skeleton Crew.

- **Pumpkin Patch** — bug-hunt trainer. Fresh tiny buggy Python
  functions, written from scratch for this project. Pick the buggy
  line or the fix, get scored, track streaks, read the explanation.
- **Ghost Guard** — guardrail evaluator. Canned adversarial
  prompt/response pairs, labelled synthetic. Attack-success rate
  before/after a small deterministic guardrail, per-category
  breakdown, and a fairness slice.

No API keys. No network at runtime. No login. All demo data is
seeded and labelled synthetic.

## One-command local run

```bash
python -m pip install -r requirements.txt
python -m uvicorn server.main:app --reload
```

Then open http://127.0.0.1:8000

Live URL: _to be added after Render deploy, verified from a clean browser._

Render free tier cold start is ~30-60s. The demo video is the
primary proof; the local run above is the fallback.

## How it works

A check is a small spec: name, input, expect, scoring. The kernel
(`kernel/`, Python standard library only) loads checks, runs them
deterministically (seeded), scores them, and emits a report card:
pass rate, per-check verdicts, fairness slices, and a one-page
model card stating what was tested and what it cannot claim.

```
Check -> Runner (seeded) -> Scorer -> Report (JSON + HTML)
```

## Repo layout

```
.kiro/                  # specs, steering, hooks — at root, NOT gitignored
kernel/                 # stdlib-only kernel
apps/pumpkin-patch/     # App 1
apps/ghost-guard/       # App 2
server/                 # FastAPI app wiring both apps
tests/                  # pytest + hypothesis property tests
demo/                   # demo script + seeded fixtures
```

## Limits, stated honestly

- Ghost Guard's pairs are canned and synthetic. Its attack-success
  numbers measure those pairs only, not real-world jailbreaks.
- Pumpkin Patch bugs are planted and tiny. They measure debugging
  practice on those functions, not general coding skill.
- The kernel is deterministic by design. It cannot evaluate
  non-deterministic or live-model behaviour without a seeded harness.

## Kiro use

See `.kiro-usage.md` for the honest log: specs, steering files,
hooks and fire counts, sessions, credits spent, tests, and limits.
Kiro Free only (50 credits/month) — Aarambh writes the code, Kiro
does spec-driven scaffolding and verification.

## Licence

MIT — see LICENSE.
