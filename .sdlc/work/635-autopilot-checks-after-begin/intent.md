---
id: 635
slug: autopilot-checks-after-begin
tier: 2
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T12:31Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-23
depends_on: [634]
serves: [O6, O3]
origin: self
fixes: [2026-12-27-23]
---

# 635 — Autopilot runs a change's acceptance checks once, after the train begins

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Autopilot lands a batch through `land_batch()` in `plugins/factory/scripts/autopilot.py`, a script
loop that runs `factory.py` commands with no model following the land skill. It runs
`factory.py accept` for each change whose record isn't a current `PASS`, then `land-check`, then
`train --begin --by autopilot`. `--begin` brings a change `land-check` marks `behind` up to date
(`_bring_up_behind()`, 415), so the accept record that ran a moment before no longer covers the
tree. `train --run` then stops at that change's `commit` ("needs accept run before its commit"), a
step autopilot can't take, and `train_ran()` ends the train with `train --stop`, putting back and
holding every change not yet landed (bug 2026-12-27-23). A check is spent twice over, and one
far-behind change stops its whole batch until the person comes back.

632 fixed the same order for the person's landing: `--begin` now prints `accept`, the changes whose
checks are still to run on the trees as brought up (`landing.accept_due()`), and the land skill runs
`accept` for those after `--begin` and before `train --run`. Its intent left autopilot's landing as
it was, so the order is still written the old way in `land_batch()`.

Moving autopilot's `accept` after `--begin` meets a second problem: today a change whose checks
fail is held before the train begins, and the rest of the batch lands. Once the checks run after
`--begin`, the change is already a live member of the train; `train --eject` refuses a change the
train names no fault in, and `train --run` would stop at its `commit`, which autopilot again can't
take.

## Outcome

- Autopilot runs each change's acceptance checks at most once per landing, on the tree that will be
  committed: after `--begin`, for exactly the changes `--begin`'s `accept` names.
- A far-behind change with checks no longer stops autopilot's train: its checks run on its
  brought-up tree, and `train --run` reaches its commit.
- A change whose checks fail or time out after `--begin` leaves the train on its own, held with why,
  as today's pre-train hold says it, and the rest of the batch lands.
- A change whose last record timed out is still held without running again (529 R13), and one whose
  record is a current `PASS` on a tree `--begin` didn't move still needs no run.
- `land_batch()` and the land skill read the same rule (`accept_due()`, through `--begin`'s
  `accept`), so the two landings can't drift on it again.

## Adds or removes

It removes `land_batch()`'s own pre-train accept loop, which decides by `_accept_state()` alone and
can't see a bring-up, in favour of `--begin`'s `accept` list. What it adds depends on the open
question below: a way for a change whose post-begin checks fail to leave the train without stopping
it.

## Affected

- **Area:** the factory's autopilot landing, and the train's begin and eject.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`land_batch()`, `train_ran()`,
  `TRAIN_COMMANDS`), possibly `plugins/factory/scripts/train.py` (`_train_begin()`'s `accept`,
  `_train_eject()`), `tests/test_autopilot.py`, `tests/test_train.py`, the factory README's
  *Autopilot* section.
- **Downstream:** every host that runs `/sdlc-factory:autopilot` with acceptance checks.
- **Contracts:** autopilot never runs a check the read-only list refuses, and lands only what its
  rules allow (AGENTS.md, *Autopilot*); `--by autopilot` is refused to any process but the loop's
  children; a train stop autopilot can't take ends in `train --stop`; the undo is recorded before a
  branch moves (422); never a stash, merge or forced reset.

## Constraints

- No check runs twice for one landing, and none runs before `--begin` on a tree `--begin` may move.
- A change whose checks fail never lands, and never stops the other changes in the batch.
- No new command or step for the person; autopilot's own run stays one yes.
- `autopilot.py` is under `[autopilot] guards`: the change is held by autopilot itself and lands
  only through the person.

## Open questions

- ~~How does a change whose checks fail after `--begin` leave autopilot's train? Recommended, not
  decided: `train --eject` accepts a change whose newest land-accept record (`_accept_last()`) is a
  failure or a time-out as its fault, cause `accept`, so autopilot ejects it and runs `train --run`
  for the rest. The alternatives: autopilot reads land-check's `behind` and runs `accept` before
  `--begin` for the rest, after it only for the far-behind ones (still needs the eject for those);
  or `--begin --by autopilot` runs the due checks itself, before writing the train state (but
  `accept` behind the harness's prompt is the person's landing's rule, and autopilot has no prompt).~~
  Resolved: `train --eject` takes checks still due before the commit (`accept_due()`) as the
  fault, cause `refusal`; autopilot ejects each before `train --run` (spec R3, R5, R6).
- ~~Does `train --stop`, after a post-begin eject, still put back only the changes not landed? Read
  in `_train_stop()` and `train_ran()`.~~ Resolved: yes, `_train_stop()` walks `train_live()`,
  which leaves an ejected change out (spec, Contracts touched).
