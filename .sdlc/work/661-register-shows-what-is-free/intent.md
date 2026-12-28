---
id: 661
slug: register-shows-what-is-free
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T09:28Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-30
depends_on:
serves: [O3]
origin: self
---

# 661 — The register drawer shows by default only the seeds nothing has taken

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O3:** the person sees at once which seeds they can start, without reading past the ones
  a change or a draft already holds.

## Problem

The person asked: "When I click on the seeds in the dashboard to open the register, I would like
to have a filter to only see which ones are not yet taken or being built. So if it shows me one
seed, for example, in the dashboard, when I look at the seeds, it should show me just the one thing
that's not yet taken from the register."

The board's Seeds button and its drawer count by two rules. The button is `register()`'s `count`
(`scripts/board.py`), `next_up()`'s `startable` (`scripts/sdlc.py`, 455 R1: the ready ideas and
bugs and the open nits, less every `taken_ids`: a seed draft's ids and each nit an open change takes
in). The drawer (`seedsView()`, `scripts/board.html`) lists `next_up()`'s `all`, every open entry,
under three filters, All, Ready to build and Needs a decision, none of which leaves the taken ones
out. On 2026-12-28 the button said 0 while the drawer listed nit 2026-12-28-28, which 660 takes in,
with `/sdlc:intent pay down the [robustness] nits` to copy as if it could be started; earlier the
same day the button said 1 while the drawer listed the seeds held by seed 2026-12-28-23's draft.

## Outcome

- The drawer opens on a new filter, **Not taken**, first among the pills, listing exactly the
  entries `startable` counts: its count equals the Seeds button's, from the same reading, never a
  second count. A test with a nit an open change takes in and a seed a draft holds shows the button
  and the Not taken pill agreeing, and neither row under it.
- All, Ready to build and Needs a decision stay. Under them, a taken row says what holds it (the
  change that takes the nit in, or the draft's lead) and offers no command to copy. A test pins it.
- The filter the person picks is still held across polls, as today.

## Adds or removes

Adds one filter and one field per row (what holds it), read from the `taken_ids` `next_up()`
already computes; the count is not computed a second way. Nothing underneath would do instead:
the drawer has to know which rows the button left out.

## Affected

- **Area:** the board's register drawer, and the register reading behind it.
- **Files & components:** `scripts/sdlc.py` (`next_up()`'s rows say what holds a taken one),
  `scripts/board.py` (`register()`), `scripts/board.html` (`SEED_FILTERS`, `seedsView()`,
  `seedRow()`), `tests/test_board.py`, `tests/test_next_up.py`.
- **Downstream:** the board's page; `status --all`, which prints `next_up()`'s `all`, unchanged in
  its text.
- **Contracts:** the board writes nothing, serves `127.0.0.1` alone and builds every node with
  `textContent`; `register()` reshapes `next_up()` and never re-ranks it; the Seeds button reads
  `startable` (455 R2).

## Constraints

- One rule for "taken": `next_up()`'s `taken_ids`, which the button already reads. The drawer
  never decides it again.
- `status`'s printed text doesn't change.

## Open questions

- Is the default filter Not taken on every open, or only until the person picks another?

## Approach

In `next_up()`, mark each row in `all` whose id is in `taken_ids` with what holds it (`taken_by`:
the change for a nit taken in, `seed <lead>'s draft` for a draft), so the board reads the same set
`startable` counts. In `board.html`, add `["free", "Not taken"]` first in `SEED_FILTERS` and make it
the default, its predicate a row with no `taken_by` (a waiting seed is never in it); under the other
filters a taken row shows `held by <taken_by>` and no copy button. Tests in `tests/test_board.py`
(the button's count equals the Not taken pill's, a taken row is left out of it and shown held under
All) and `tests/test_next_up.py` (`taken_by` on a nit an open change takes in and on a seed a draft
holds), each failing without the change.
