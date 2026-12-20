---
id: 501
slug: stalled-says-how-long
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T13:18Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-31
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-20-31]
---

# 501 — A stalled change says how long it has sat, and the deploy drawer names no cause it can't know

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A Stalled card on the board says when its idle step started as a UTC clock time ("Stalled at
review since 14:05 UTC"), in its state line and again in its stalled line (`yours()` in
`scripts/board.py`, its `words` and its `detail`). A person reading it has to convert to their own
time zone and work out how long it has sat. It should say how long ago, in the reader's terms:
"Stalled at review for 25 minutes" (or "… 2 hours"). `status`'s *Stalled* section prints the same
clock time (`stalled at <step> since HH:MM UTC`, in `scripts/sdlc.py`'s status printer), so the
two read the same stall differently from what a person needs. Bug 2026-12-20-31, low, introduced by
457-one-action-row-and-drawer-head.

Beside it, nit 2026-12-20-32, left undone by 488: the board's deploy drawer, once its entry is gone,
says `No open deploy for <change> now: sdlc.py deployed cleared it.` (`paintDeploy()` in
`scripts/board.html`). An entry also goes when a rerun's deploy exits 0, so the sentence can name
the wrong cause. `test_the_deploy_drawer_is_built_by_h` pins the wording.

## Outcome

- A Stalled card's state line and its stalled line say how long the step has sat idle, `Stalled at
  <step> for <n> minutes` (hours past the hour, days past the day), from the stall's `since` and the
  entry's own `now`, with no clock time and no `UTC`.
- `status`'s *Stalled* line says it the same way, `stalled at <step> for <n> minutes: <command>`.
- The deploy drawer, with its entry gone, says `No open deploy for <change> now.` and names no cause.
- `tests/test_board.py`'s pins on both wordings (the yours table, the stalled card's `detail`, the
  deploy drawer's sentence) and `tests/test_stalled.py`'s say the new words; `./check.sh` passes.

- **Moves O3:** a stalled change reads at a glance, with nothing to work out before the person
  acts on it.

## Adds or removes

It changes two lines of wording and adds no field: `stalled_of()` already gives `since`, and the
entry already carries `now`. A `for <n> minutes` duration replaces the clock time rather than
sitting beside it. The drawer's sentence loses its cause clause.

## Affected

- **Area:** the board and `status`'s Stalled section
- **Files & components:** `scripts/board.py` (`yours()`), `scripts/board.html` (`paintDeploy()`),
  `scripts/sdlc.py` (the status printer's Stalled lines), `tests/test_board.py`,
  `tests/test_stalled.py`
- **Downstream:** a person reading the board or `status`; nothing parses either line
- **Contracts:** the board reads no clock of its own: `yours()` reads `now` from the entry, as it
  reads every other field (its docstring's "It reads no file and no clock")

## Constraints

- `yours()` stays a reader of the entry's fields: the duration comes from `entry["now"]` and the
  stall's `since`, never from a clock it reads.
- The board and `status` word a stall the same way, so a person reading either reads one answer.
- Every node is still built with `h()`.

## Open questions

- ~~Minutes, or the short `12m` form `status` uses for `touched`?~~ Resolved: the words the bug asks
  for, `for 25 minutes` and `for 2 hours`, since this line is read as a sentence; `touched 12m ago`
  stays as it is.

## Approach

Add one small formatter for an idle span in words (`25 minutes`, `2 hours`, `3 days`, singular at
one), beside `_ago()` in `scripts/sdlc.py`, and use it in the status printer's Stalled line and in
`board.py`'s `yours()` (as `sdlc.<name>`), each from the stall's `since` and the record's `now`.
Change `paintDeploy()`'s empty sentence to `No open deploy for ${open.deploy} now.`. Move the pins
in `tests/test_board.py` (the `yours` table's stalled row, the stalled `detail`, the deploy drawer
test's sentence) and `tests/test_stalled.py` to the new words, and add a case for the hour and day
forms of the formatter.

Nits taken in: 2026-12-20-32.
