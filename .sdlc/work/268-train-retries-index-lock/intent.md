---
id: 268
slug: train-retries-index-lock
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:55Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-47]
serves: [O6]
origin: self
---

# 268 — A landing train waits out git's lock instead of calling it a refusal

## Problem

When a landing train's `commit` step meets a transient `index.lock` held by another git process,
`land` fails and the train records it as a refusal (`_land_refused()`,
`plugins/factory/scripts/landing.py`): a stop whose next step is `eject`, which the loop
(`_run_loop()`) never retries. `landing.py` has no lock handling today. Seen on 248's landing:
the only way on was `train --stop` and a fresh landing.

## Outcome

- A train step that fails on git's lock (`index.lock` exists, "Another git process seems to be
  running") is retried after a short wait, a bounded number of times, before it is a refusal.
- Any other refusal is recorded at once, as today.
- A refusal after the retries are spent says the lock was the cause, and the way on is to rerun
  the landing, not to eject.
- Tests: a step that fails on the lock once and then succeeds lands; one that fails on it every
  time stops with the lock named; a real refusal isn't retried.
- **Moves O6:** a landing stops for its person only for what needs them, not for another git
  process's moment.

## Approach

- In `landing.py`, tell git's lock message from a refusal where the loop runs a step's command,
  and retry that step (a few tries, a short wait between) before `_land_refused()` records it.
- Tests in `tests/test_landing*.py` with a fake git that holds the lock for one or every try.

## Constraints

- A retry never forces, removes the lock file, or changes what the step does.
- `landing.py` is a `[review] sensitive` path: the run reviews at full depth.

## Open questions

- How many tries, and how long a wait? A constant, as `GATE_FIXES` is, or a `[land]` key?
