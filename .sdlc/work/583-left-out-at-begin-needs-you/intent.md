---
id: 583
slug: left-out-at-begin-needs-you
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T01:46Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-4
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-26-4]
---

# 583 — A change the train leaves out at begin shows under Needs you

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When `train --begin` leaves a change out, only the person can move it on, but `status` and the
board never put it under Needs you. Begin leaves a change out when its far-behind move is refused:
a conflict with the base git can't settle, `sdlc.py base` refusing, or `resolve --abort` failing.

On 2026-12-26 the person landed 576 and 555 as one train. 555 was 28 commits behind main and
conflicted with it in `tests/test_autopilot.py`, so begin left it out, as an ejection with cause
`refusal`. Status showed it only as Landing `→ /sdlc-factory:land 555 (behind main by 28: rebase and
ship again)` and Train `put back`. The board kept it in its Landing column, since its stage was
already `shipped` from an earlier landing, which made it look as though it had joined the train.
The person's rule: what needs them belongs under Needs you.

The cause: for `test` or `shipped`, `needs_of()` (`scripts/sdlc.py`) adds a need only on a
landing stop (`land_stop`, read by `run_records.read_land_stop()` from `runs/land-step.md`) or a
train landing whose loop isn't running (`loop_idle`). Every ejection the loop makes records
`STEP: eject` in the change's `runs/land-step.md` (`train.py`, `factory._record_land(..., "eject",
...)`), which reads as a landing stop. `_train_begin()`'s left-out path writes only the train's
state, so no stop is recorded. The change's `land-step.md` still holds whatever the last landing
left (555's read `STEP: recheck`), and while the loop runs, `loop_idle` is false.

Status's Landing pointer, `→ /sdlc-factory:land 555 (… rebase and ship again)`, also names a
command that can't get past the conflict by itself: a rerun meets the same refusal at begin.

## Outcome

- A change `train --begin` leaves out shows under Needs you on `status` and the board, whether or
  not the loop is running. Its need names why it was left out and its way on, for example
  `left out of the train: conflicts with main in tests/test_autopilot.py: resolve it with
  /sdlc:ship 555 from its worktree, or sdlc.py resolve, then /sdlc-factory:land 555`.
- The need goes once the change lands, or once a later landing records another step for it.
- **Moves O3:** a change left out of a train is never mistaken for one landing.

## Adds or removes

No new rule in `needs_of()`. Begin's left-out path writes the same `eject` landing record every
other ejection already writes, which `needs_of()`, `status` and the board already read as a stop.
The one addition is that record's wording, which must name the way on.

## Affected

- **Area:** the factory's landing train, and core's reading of a landing stop.
- **Files & components:** `plugins/factory/scripts/train.py` (`_train_begin()`), possibly
  `scripts/sdlc.py` (`needs_of()`'s stop wording, and the Landing pointer for a change whose stop
  is begin's), and `tests/test_land.py`, `tests/test_status.py` or `tests/test_board.py`.
- **Downstream:** the person reading `status` and the board. `/sdlc-factory:land`'s `resume.md`
  reads a stop's record. 580 (in flight) changes the same `_bring_up_behind()` path: once it lands,
  a conflict git can't settle stays in the train for the resolver, and only the other refusals are
  left out.
- **Contracts:**
  - `runs/land-step.md`'s shape (`LAND_STOPS`, `STEP_RE`, `AFTER_RE`, `PROBLEM_RE` in
    `scripts/run_records.py`), read by both scripts: extended, never redefined;
  - `needs_of()` is the one place the need rules live, for the board and `status` alike;
  - `MEMBER_LIFECYCLE`'s `(None, "ejected", "train --begin")`.

## Constraints

- Begin still writes nothing for a change it leaves out but its records: no commit, no branch move
  beyond what `fresh`'s undo covers, no register edit.
- A begin that refuses outright (nothing moved, no train began) records nothing new.

## Open questions

- Does a rerun of `/sdlc-factory:land` that leaves the change out again replace its stop, or
  keep the first? Recommended: replace it, so the need names the newest reason.

## Approach

In `_train_begin()` (`plugins/factory/scripts/train.py`), for each change in `left`, write its
landing record as the loop's ejections do. Call `factory._record_land(tree, folder, "eject", …)`
with an `AFTER:` of `train --begin` and a first problem holding the reason begin already composes,
followed by its way on: `resolve it with /sdlc:ship <NNN> from its worktree, or sdlc.py resolve,
then /sdlc-factory:land <NNN>`. Also append the change's `runs/ejections.jsonl` row through
`_record_ejection()` with cause `refusal` and the train's `began`, as the loop's ejections are
recorded, so the retrospective counts it.

In `needs_of()` (`scripts/sdlc.py`), keep the rule as it is, but where the stop names a problem,
word the need from that first problem rather than from `after` alone. A left-out change then reads
`landing stopped at train --begin: <reason and way on>`. Status's Landing pointer for a shipped
change whose stop is begin's names the stop's way on, not `rebase and ship again`.

Tests:
- `tests/test_land.py`: a begin that leaves a change out leaves `runs/land-step.md` reading as a
  stop (`read_land_stop()` not None) with the reason and way on, and an ejections row with cause
  `refusal`.
- `tests/test_status.py` or `tests/test_board.py`: such a change, at `test` and at `shipped`, has
  that need while the train's loop runs, and none once a later landing step is recorded.

Build it after 580 lands, or rebase onto it. 580 narrows which refusals are left out, so this
change's test fixture should use a refusal 580 keeps leaving out (`fresh_branch` returning
`refused`), not a conflict.
