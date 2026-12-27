---
id: 640
slug: stop-names-its-own-way-on
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T14:58Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-27-29
depends_on: [635]
serves: [O3]
origin: self
---

# 640 — A train's stop names its own way on when a change's edits won't go back

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a landing train puts a change back and what it must carry won't apply to the change's
pre-train commit, `train.py`'s `_put_back()` refuses and nothing moves (634, 581). Its two refusals
say different things, and neither fits `train --stop`:

- The left edits' refusal (634 R6) ends "discard or change them in <worktree>, then run
  `train --eject <NNN>` again". `--eject` shows it as is. `--stop` reports the same words as a
  problem, though a stopped train has no change left to eject: after a stop, the way on is to keep
  or discard the edits and put the branch back by hand (the change's undo).
- The patch rounds' refusal (581) ends at git's words, "the train's patch rounds (patch-1) won't
  apply to its pre-train commit <sha>: …", with no way on for either caller.

`_put_back()` can't word the difference because it doesn't know whether `--eject` or `--stop` called
it (idea 2026-12-27-29, left undone by 634).

## Outcome

- A `--eject` that refuses on either kind of carry ends with the way on for an eject: what to change
  or discard, where, and `train --eject <NNN>` again.
- A `--stop` that can't put a change back on either kind reports, for that change, the way on after
  a stop: what to keep or discard, where, and the command that puts the branch back by hand (its
  undo, `git -C <worktree> reset --keep <pre-train sha>`), never `train --eject`.
- Every other refusal and message of `--eject` and `--stop` reads as it does today.

## Adds or removes

Adds one argument to `_put_back()` naming its caller, and the two ways on it chooses between. A
simpler route, dropping the way on from the refusal and letting each caller append its own, was
weighed: it would do as well if the callers can tell which refusal they got, so the builder may take
it instead where that is plainly smaller, and says so.

## Approach

- `_put_back()` (and `_carry_rounds()`'s helper that words the "won't apply" refusals, around line
  660) takes who called it (`"eject"` or `"stop"`), passed by `_train_eject()` and `_train_stop()`.
- The left edits' refusal and the patch rounds' refusal each end with the caller's way on: for an
  eject, `discard or change them in <worktree>, then run train --eject <NNN> again` (the patch
  rounds' one names the round to change, or `/sdlc-factory:build <NNN>` where a patch round should
  build it again); for a stop, `keep or discard them in <worktree>, then put the branch back with
  git -C <worktree> reset --keep <pre-train sha>`, the sha `_back_to(mine)` gives.
- Tests beside 634's and 581's put-back tests in `plugins/factory/tests/test_train.py`: a stop over a
  change whose left edits won't apply reports the stop's way on and no `train --eject`; an eject
  over the same reports the eject's; a patch round that won't apply gives each caller its way on;
  each fails against today's code. 634's R6 test is updated to the eject's wording if it changes.
- The factory README's put-back paragraph and `land/resume.md`, where they quote the refusal, follow
  the new words.

## Affected

- **Area:** a landing train's eject and stop, when a change's carried edits won't apply.
- **Files & components:** `plugins/factory/scripts/train.py` (`_put_back()`, the carry's refusals,
  `_train_eject()`, `_train_stop()`), `plugins/factory/tests/test_train.py`, the factory README and
  `plugins/factory/skills/land/resume.md` where they quote it.
- **Downstream:** a person reading why a train couldn't put a change back.
- **Contracts:** `train.py` is sensitive (`[review] sensitive`); a put-back that refuses moves
  nothing (634 R7); no git call names the base branch; the undo printed is the one the train
  already records.

## Constraints

- No wording a put-back prints may name a command that can't run in that state.
- Nothing a put-back does, as against what it says, changes.

## Open questions
