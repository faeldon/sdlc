---
id: 265
slug: autopilot-hands-back-held
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:54Z
updated: 2026-12-07
shipped: 2026-12-07
idea:
depends_on:
fixes: [2026-12-04-43]
serves: [O6]
origin: self
---

# 265 — Autopilot hands a held change back ready to land

## Problem

Autopilot holds a change that touches the code it runs or a guarded path (`hold_causes()`,
`plugins/factory/scripts/autopilot.py`), but leaves it at `stage: build` even once its
`decision.md` reads READY. When the run ends, nothing hands it back to `stage: test`, so
`/sdlc-factory:land`'s `land-check` (which takes only `stage: test` changes) never sees it, and
`status` lists it under Building. On 2026-12-04, run 20261204T074031Z held 250, 251 and 252, each
with a READY decision and `verdicts` reading `done`; the landing couldn't take them until the
supervisor ran `factory.py stage <NNN> test` by hand for each.

## Outcome

- When autopilot holds a change whose `verdicts` reads `done`, it moves it to `stage: test`, as the
  supervisor's Step 3 does, at the hold, and again at the run's end for any held change it missed.
- The hold itself and its causes are unchanged: a held change is still never landed by autopilot.
- A test runs a hold on a READY change and finds it at `stage: test`, and `land-check` lists it.
- **Moves O6:** a change autopilot built and held is ready for its person's landing without a hand
  step nobody told them about.

## Approach

- In `autopilot.py`, where a change is held (`hold_causes()` returns causes for a change whose
  decision is in), stage it `test` through `factory.py stage`, the command the supervisor uses.
- At the run's end, stage `test` every held change whose `verdicts` reads `done` and that is still
  at `stage: build`.
- Tests in the autopilot suite: a held READY change ends at `stage: test`; a held change whose run
  isn't done stays where it is.

## Constraints

- Autopilot still never lands a held change, and `Sdlc-Landed: by=autopilot` never appears on one.
- `autopilot.py` is a `[review] sensitive` path: the run reviews at full depth.

## Open questions

- Does an ESCALATE that autopilot holds move to `test` too (as a supervisor's would), or only a
  READY?
