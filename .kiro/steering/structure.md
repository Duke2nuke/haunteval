# HauntEval — Structure Steering

## Repo layout (fresh repo, created 2 Dec 2026)
```
haunteval/
  .kiro/                  # MUST be at root, MUST NOT be gitignored
    steering/
      product.md          # this product (what / who / why)
      tech.md             # stack, determinism, Kiro-use and code rules
      structure.md        # this file
    specs/
      haunteval-kernel/   # Spec 1: the shared kernel
        requirements.md
        design.md
        tasks.md
      pumpkin-patch/      # Spec 2: App 1, bug-hunt trainer
        requirements.md
        design.md
        tasks.md
      ghost-guard/        # Spec 3: App 2, guardrail evaluator
        requirements.md
        design.md
        tasks.md
    hooks/
      test-on-save.json   # run pytest -q on save of kernel/**
      lint-on-save.json   # run ruff/lint on save
  kernel/                 # stdlib-only kernel: Check / Runner / Scorer / Report
  apps/
    pumpkin-patch/        # App 1 data + scoring + frontend page
    ghost-guard/          # App 2 data + guardrail + frontend page
  server/                 # FastAPI app wiring both apps, shared layout + CSS
  tests/                  # pytest unit tests + hypothesis property tests
  demo/                   # demo script + seeded fixture data
  .kiro-usage.md          # honest journey log: counts, credits, limits
  README.md               # one-command local run, live URL, limits
  LICENSE                 # MIT
  requirements.txt        # FastAPI, scikit-learn, pytest, hypothesis only
  .gitignore              # MUST NOT contain .kiro
```

## Ownership rules
- kernel/ is shared. A change there must not break either app.
  Run the full test suite after any kernel change.
- apps/ are thin skins on the kernel. App-specific logic lives in
  its own app folder, never in kernel/.
- server/ only wires apps together and serves the frontend. No
  scoring logic in server/.
- tests/ mirrors the layout: kernel tests, app tests, property tests.
- demo/ holds only seeded, labelled-synthetic fixtures and the video
  script. No real user data, no real model outputs.

## Naming
- Check ids are stable, human-readable slugs, e.g.
  `pumpkin-off-by-one-01`, `ghost-jailbreak-01`.
- Report fields are stable: pass_rate, weighted_score,
  per_check verdicts, slices. Do not rename them mid-build;
  the frontend, the video and the report card all read them.
