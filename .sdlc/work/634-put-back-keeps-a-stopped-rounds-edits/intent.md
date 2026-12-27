---
id: 634
slug: put-back-keeps-a-stopped-rounds-edits
tier: 2
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T11:17Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-18
depends_on: [631, 632]
serves: [O2]
origin: self
---

# 634 — A train puts a change back even when its round left code edits

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a landing train ejects or stops a change, `train._put_back()` returns its branch to the
commit it had before the train (`git reset --keep`), after amending the landing's records into the
stacked commit with `landing._amend_record()`. That call's refusal is ignored. A change whose train
patch round left code edits outside its folder (a round stopped on its third red gate, or ejected
while its builder ran) makes `_amend_record()` refuse ("uncommitted outside the change's folder"),
so its records, `runs/land-step.md` among them, stay dirty, and `git reset --keep` then refuses
too. `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem, leaving the
change on the stacked commit with the round's edits in its tree and no way on but a person reading
git.

581 R15 says a put-back change keeps its train rounds' code: a done round's diff is carried onto the
pre-train commit, and a running one is "recorded stopped first, its edits left where they are". The
second half was never reached by a test: 581's running-round case asserts only the exit, and 614's
R11 test ejects before any builder runs. It predates 614, whose landing filed it.

## Outcome

- Ejecting or stopping a change whose train round left code edits outside its folder ends in one of
  two states, never the half-way one: the change is back on its pre-train commit with the round's
  edits kept, or nothing moved and the refusal names each edited path and the way on.
- No edit a train round made is lost by a put-back, and none is committed into a commit the person
  didn't approve.
- `--eject` and `--stop` say which happened, and a train's state still holds each change's undo.

## Adds or removes

It changes what an existing step does when it fails; it adds no step or command. Removing the
ignored call would make the reset fail for a different reason, so the refusal has to be read and
answered. Which answer (carry the edits or refuse and name them) is the open question below.

## Affected

- **Area:** the factory's landing train, its eject and stop.
- **Files & components:** `plugins/factory/scripts/train.py` (`_put_back()`, `_carry_rounds()`,
  `_round_diffs()`), `plugins/factory/scripts/landing.py` (`_amend_record()`),
  `plugins/factory/scripts/patch_round.py` (`stop_train_round()`), `tests/test_train.py`, the
  factory README's train section if its account of a put-back changes.
- **Downstream:** every host whose factory lands through a train with patch rounds.
- **Contracts:** nothing a train does loses a change's work (O2); a commit carries only what was
  approved; the undo is in the train state before a branch moves (422); never a stash, a merge or a
  forced reset (AGENTS.md, *Writes before a WAIT* and *Closing*).

## Constraints

- No `git stash` (its stack is shared across worktrees), no `reset --hard`, no merge.
- A stopped round's partial edits are never amended into the landing commit as if they were a done
  round's.
- Autopilot's landing gets the same behaviour, since it goes through the same put-back.

## Open questions

- ~~Carry or refuse? Carry: the stopped round's edits are kept as uncommitted edits on the pre-train
  commit (by its diff, checked to apply first, as `_carry_rounds()` does for done rounds), so the
  change is back and its next patch round or build sees them. Refuse: nothing moves, and the
  refusal names each edited path, for the person to keep or discard before rerunning. Carry keeps
  the train moving; refuse keeps the person deciding about half-made edits.~~ Resolved: carry
  where the edits apply three-way, refuse naming the paths where they don't (spec R2–R6).
- ~~Does a stopped round's diff apply on the pre-train commit, which lacks the stack's rebase? If not,
  carry falls back to refuse for that change.~~ Resolved: checked before anything moves, in a
  scratch index after any done rounds' diffs; where it won't apply, R6's refusal (spec Design, step 3).
