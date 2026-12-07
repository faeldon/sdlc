---
id: 308
slug: ready-wait-cleared
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:56Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-11-22-43, 2026-12-07-7]
depends_on:
serves: [O3]
origin: self
---

# 308 — A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

## Problem

"Ready and waiting" (`ready_wait` on a `Close` commit's `Sdlc-Lead` trailer, `metrics.py`) is the
largest share of a factory change's lead time: 26% at the retrospective of 2026-11-22 (n=34) and
43% at the retrospective of 2026-12-07 (n=51), against 5% for agents working. It is one number, so
no retrospective can say what a change at `stage: test` waits on until its landing begins: the
person's yes, a train to form, a gate slot, another change's landing, or acceptance checks that
weren't cleared (2026-12-07-7).

One cause is known: a change's acceptance checks (`checks.md`) run only through `accept`, which the
builder never records for the landing, so the landing's question offers checks still to run and
its Step 3 runs them just before the train, as 293's and 295's did on 2026-12-07; in the 2026-11-22
window the landing ran 34 acceptance steps across 16 changes, and Tier 1's median lead time (298
minutes) was above Tier 2's (185) (2026-11-22-43).

## Outcome

- A change's `ready_wait` is split by cause on its `Close` commit's lead trailer, from records that
  already exist or that the factory starts writing: waiting for the person's yes to land, for a
  train to form or another change's landing, for a gate slot, for acceptance checks, and the rest
  as one remainder, so the parts add up to `ready_wait`; the retrospective reports each part's
  share.
- A change's acceptance checks are run and recorded, vouched, before the change reaches
  `stage: test`, on its build as it stands, so the landing's question shows them already passed and
  the landing runs them only again as stacked; a `checks.md` edited after that record is run again
  before the question, as today.
- The landing's yes and train behave as today for a change whose checks fail or whose record is
  stale.
- Each part has a test that fails without it, and the existing lead-time figures read as today for
  changes closed before this one.
- **Moves O3:** the largest wait in a change's life is named, and the part the factory can clear
  itself is cleared before the person is asked.
