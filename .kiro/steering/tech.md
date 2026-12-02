# HauntEval — Tech Steering

## Stack (all free, no API keys)
- Python 3.11+
- Kernel: Python standard library ONLY. No pip dependencies for the core.
  This is a deliberate constraint: the template must run anywhere.
- Web layer: FastAPI, vanilla JS + CSS single-page frontend served by
  FastAPI. No build step, no npm.
- Guardrail classifier (Ghost Guard only): scikit-learn
  TfidfVectorizer + LogisticRegression, trained on the canned pairs at
  startup. Tiny, <1s, vendored data. Rules-only fallback if time slips.
- Tests: pytest + hypothesis for property tests.
- Hosting: Render free tier for the live FastAPI app. Hugging Face
  Spaces as backup host. Cold start (~30-60s) is stated in the video
  and README; the video is the primary proof, plus a one-command
  local run.

## Determinism rules
- Every run is seeded. Same checks + same seed = identical report.
- No network calls at runtime. No randomness without a seed.
- Scores are always in [0, 1]. An empty check-set is handled, not a crash.
- Report output is JSON + an HTML card, from the same scored data.
  The HTML card must never disagree with the JSON.

## Kiro-use rules (Kiro Free: 50 credits/month)
- Aarambh writes the code. Kiro does spec-driven scaffolding and
  verification only, sparingly.
- Autopilot OFF, model on Auto. Stop after each task, review the diff,
  run your own check before committing.
- Read requirements + design before letting any task run.
- Each spec task cites its requirement and is one logical unit.
- Trust the workspace first. Untrusted workspaces silently disable
  hooks, so verify hooks actually fire.

## Code rules
- Kernel code must stay stdlib-only. If a file in kernel/ needs an
  import outside the stdlib, it belongs in apps/ or server/, not kernel/.
- No secrets in the repo. No API keys, no tokens, no .env with real
  values. .env is gitignored.
- Fresh, newly written demo data only. Pumpkin Patch bugs are written
  from scratch for this project. Ghost Guard pairs are newly written
  and labelled synthetic.
- Every public claim must be reproducible from the repo: run the tests,
  run the seeded demo, get the same number.
