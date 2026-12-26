---
id: 601
slug: begin-stop-next-step
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:12Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-14
depends_on:
serves: [O3]
origin: self
---

# 601 — The board's next step for a change left out at begin names its own way on

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Left undone by 583-left-out-at-begin-needs-you, carried forward when it landed: the board's next
step for any stopped landing (`scripts/board.py`, the `landing.get("stopped")` branch of its next
step) reads `the landing stopped at <after>: fix what it names, then /sdlc-factory:land NNN, or
/sdlc:close NNN by hand` (`/sdlc:ship NNN` before it shipped). For the stop `train --begin` records
for a change it leaves out (`after` is `run_records.BEGIN_AFTER`), a close or ship by hand is no way
on: the branch is behind the base branch, which is why begin left it out. The need `needs_of()`
words for the same stop already names the right way on, from the stop's problem, so the board's
card says one thing and its own need another.

## Outcome

On the board, a change `train --begin` left out shows a next step that names no close or ship by
hand: it says the train left it out at begin, with the stop's own reason and way on, as its need
under Needs you does, and `/sdlc-factory:land NNN` once that is done. Every other stopped landing's
next step is unchanged. A test pins both: a begin stop's next step has no `by hand`, and a stop at
another step keeps it.

## Adds or removes

Patches one branch of the board's next step: a begin stop is worded from its problem, as
`needs_of()` already words it, in place of the hand close or ship it can't use. Removing the hand
way from every stop would lose it where it does work (a stop at close, or before the commit), so
the case is told apart by the `after` the stop already records.

## Affected

- **Area:** the board's next step for a stopped landing.
- **Files & components:** `scripts/board.py`, its tests (`tests/test_board.py` or where the
  landing-stop next step is pinned).
- **Downstream:** a person reading the board's card; `status`'s need is unchanged.
- **Contracts:** the board writes nothing and builds every node with `textContent`; the next step's
  words for other stops stay as they are.

## Constraints

- No other stop's next step changes.
- The board writes nothing.

## Open questions

- Does the next step quote the stop's whole first problem, as the need does, or only its way on?
  Recommended: the whole first problem, so the card and the need agree.

## Approach

In `board.py`'s next step, inside the `landing.get("kind") == "land" and landing.get("stopped")`
branch, when `landing.get("after") == sdlc.run_records.BEGIN_AFTER` (or the constant the board
already reads it through), return `the train left it out at begin: <first problem>, then
/sdlc-factory:land NNN`, taking the problem from the same record `needs_of()` reads; with no
problem recorded, `the train left it out at begin: bring it up to date with /sdlc:ship NNN from its
worktree, or sdlc.py resolve, then /sdlc-factory:land NNN`. Every other stop keeps today's words. Add
a test beside the existing landing-stop next-step test for each case.
