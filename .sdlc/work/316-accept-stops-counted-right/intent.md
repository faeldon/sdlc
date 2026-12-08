---
id: 316
slug: accept-stops-counted-right
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T00:36Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-10, 2026-12-08-11]
depends_on: [313]
serves: [O4]
origin: self
fixes: [2026-12-08-10]
---

# 316 — Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two leftovers from 308-ready-wait-cleared's review, both about a change's acceptance checks at the
landing:

- The retrospective's `accept_stops` (`scripts/factory_records.py`, documented in
  `docs/REFERENCE.md` near line 1581) counts every attempt in `build/land-accept.md` as "a stop for
  the person". The train loop also records an attempt there when it runs `accept` itself on a
  stacked change (`RUN_STEPS` in `landing.py`), which stops nobody, so the figure overcounts the
  stops the landing puts to a person; 308 only left its own `precheck` attempts out
  (2026-12-08-10, high).
- `_land_readiness()` in `plugins/factory/scripts/landing.py` (near line 1630) asks for `accept`
  only at `stage: test`. A change whose landing commit was refused is already stamped `shipped`,
  so `land --by person` on its rerun would commit with its checks unpassed; `auto` is refused by
  the signal, but a person's rerun is not (2026-12-08-11, found by reading, not run).

## Outcome

- `accept_stops` counts only the attempts that stopped a person: the ones `accept` recorded when a
  person ran it, at the landing's Step 3 or behind a train's `accept` stop, never the train loop's
  own as-stacked runs or `precheck`'s; REFERENCE.md says which count, and a test with each kind in
  one record fails if any is miscounted.
- A rerun of `land --by person` on a change whose commit was refused, with checks not passed on it
  as it stands, is refused and asks for `accept` first, as at `stage: test`; a test reproduces the
  refused-commit path and fails without the fix.
- Every other landing reads and refuses as today.
- **Moves O4:** the retrospective's count of landing stops is the stops a person met.

## Affected

- **Area:** the retrospective's landing figures; the landing's readiness
- **Files & components:** `scripts/factory_records.py`, `docs/REFERENCE.md`,
  `plugins/factory/scripts/landing.py`, their tests (`tests/test_retro.py`, `tests/test_land.py`)
- **Downstream:** the retrospective's report; anyone rerunning a landing after a refused commit
- **Contracts:** `landing.py` is `[review] sensitive`; `factory_records.py`'s parsing copies stay
  pinned to `factory.py`'s (`tests/test_modules.py`); the records ledger vouches the accept record

## Constraints

- An attempt's kind is told from what the record already holds (a `By:` line or the step that
  wrote it); if none tells them apart, the writer adds a line, never the reader a guess.
- The landing's question and its yes are unchanged.

## Open questions

- Does `build/land-accept.md` already say who ran each attempt, or does the train loop need to
  write a `By: train` line?

## Approach

Read how `accept`, `precheck` and the train loop's `accept` step write `build/land-accept.md`. If
the record can't tell a train's run from a person's, have the train loop's write mark it (as
`precheck`'s `By: precheck` does), then have `factory_records.py`'s `accept_stops` count only a
person's, and say so in REFERENCE.md. In `_land_readiness()`, ask for `accept` on a shipped change
whose last commit was refused (`_commit_failed()`) as at `stage: test`. Add a test for each, then
run the gate.
