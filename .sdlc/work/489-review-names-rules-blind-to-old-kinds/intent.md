---
id: 489
slug: review-names-rules-blind-to-old-kinds
tier: 1
impact: none
stage: shipped
created: 2026-12-20
opened: 2026-12-20T07:43Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-9
depends_on:
serves: [O6]
origin: self
---

# 489 — The review names a new rule that misses an existing kind of line or state it reads

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Escapes rose from 0.02 to 0.09 per change: 11 of 117, all Tier 2 factory changes (0.06 against
0.04, counted by close). No finding in any escaping change's review names its bug. Most share one
shape: a new rule over the ledger, a run's records or a change's stages, written for the kinds its
change added and blind to one already there.

- 456 missed a patch round finished before the first landing (2026-12-20-4) and a
  `Before the slow gate:` line (2026-12-20-6).
- 378 numbered an added requirement over an existing one (2026-12-19-19).
- 377 read a command only in one position (2026-12-15-17).

`.sdlc/REVIEW.md`'s "The ways this repo's code fails" names no such class, so no reviewer is told
to look for it. Its nearest bullet, "A reader of what an agent writes, built for one shape", is
about an agent's reply, not the records and states the repo already holds.

## Outcome

`.sdlc/REVIEW.md`'s Pass 1 holds the bullet below. Every factory reviewer and ship's review read it
from then on, and a review of a new rule over the ledger, a run's records or a change's stages asks
whether it handles every kind already there.

- **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records
  or a change's stages that handles the kinds its change added and not the ones that already
  exist: a `Before the slow gate:` line, a patch round done before the first landing, an added
  requirement's number, a command in another position. Name every kind the reader can meet, and
  test the rule on each.

## Adds or removes

It adds one bullet to the review doc. Nothing underneath can take its place: the class is about
judgement on a new reader, which no single lint or test can catch for every reader to come.

## Affected

- **Area:** this repo's review doc.
- **Files & components:** `.sdlc/REVIEW.md`.
- **Downstream:** every factory reviewer and `/sdlc:ship`'s review, which read the doc.
- **Contracts:** `.sdlc/REVIEW.md` holds only this repo's answers, each under a heading the guide
  has and none restating the guide (`tests/test_defaults.py`).

## Constraints

- The bullet goes under Pass 1's existing list, not under a new heading.
- It restates nothing in `guide/review.md`.

## Open questions

None.

## Approach

Add the bullet, as worded in the Outcome, to the end of `## Pass 1 — Correctness` in
`.sdlc/REVIEW.md`, after "Two versions of the plugin's code in one run", wrapped as the file wraps.
Run the gate, `tests/test_defaults.py` included, to show the doc still holds only this repo's
answers.
