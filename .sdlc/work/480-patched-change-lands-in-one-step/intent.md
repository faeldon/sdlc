---
id: 480
slug: patched-change-lands-in-one-step
tier: 2
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-19T22:35Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-4
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-20-4]
---

# 480 — A change with a done patch round lands in one commit step

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-20-4. On 2026-12-20, 476 landed in a train with 477 and 478. 476's patch round 1 had
ended `done` at `stage: test`, before any landing commit existed. The train's first step for it
was `commit`: `train --run` ran `land 476 --by person`, which took the `stage: test` branch of
`_land_step()` (`plugins/factory/scripts/landing.py`), ran `sdlc.py ship` and committed with
`_land_commit()`. `ship` stages the whole worktree, so the patch round's paths were already in
that commit, but nothing wrote a vouched `build/patch-1.amended`, and the commit message had no
`Patched (patch-1): D5` paragraph.

The train's next reading (`landing.py` ~3727) still found `patch_unamended()` non-empty with the
change's `pre` unset, and named `commit` for 476 again with the train state unchanged. So
`_run_loop()` stopped with "train named commit for 476-… twice in a row with nothing changed: the
step didn't take". A rerun of the loop called `land` a second time. Its `stage: shipped` branch
ran `_amend_patch()`, which wrote the `.amended` record, added the `Patched (patch-1):` paragraph
and amended the commit, and the train then landed all three. No work was lost, but every change
whose patch round finishes before its first landing stops the unattended loop once, and a person
has to rerun it.

## Outcome

- A change at `stage: test` with a done patch round lands through one `land <NNN> --by person`
  call: its landing commit holds the round's paths, the vouched `build/patch-<k>.amended` record
  and the `Patched (patch-<k>): …` paragraph. The train's next reading names `stack`, not
  `commit`.
- A change a train put back keeps today's behaviour: a patch round built after its own commit is
  amended into it at its next `commit`, once (456 R18).
- A test drives a train over a change whose patch round is done before its first landing and
  shows `train --run` reaching `stack` without stopping. It fails on today's code.

## Adds or removes

It patches the first landing commit so it does what the put-back amend already does for a patch
round built after the commit. That could be done in either of two ways:
- the first commit writes the `.amended` record and the paragraph itself;
- `patch_unamended()` counts only rounds done after the landing commit.

The first keeps the paragraph on the commit, and the paragraph is what records what the round
patched. Removing the `pre is None and patch_unamended()` check would take away the put-back
amend that 456 R18 needs.

## Affected

- **Area:** the factory's landing (`plugins/factory/scripts/landing.py`).
- **Files & components:** `_land_step()`'s `stage: test` branch and `_land_commit()`,
  `_amend_patch()`, `patch_unamended()`, the train's reading at its step 1, and
  `tests/test_factory_landing.py` or `tests/test_train.py`.
- **Downstream:** every factory landing of a change with a patch round. The commit's `Patched
  (patch-<k>):` paragraph is for people reading history; nothing under `scripts/` parses it.
- **Contracts:** how a change's folder is committed (the `.amended` record joins the landing
  commit). The landing commit's message shape is unchanged: the `Patched (patch-<k>):` paragraph
  already exists. The records ledger: the `.amended` record is vouched before it is written, as
  `_amend_patch()` does now.

## Constraints

- The landing never edits code. Only records and the message change.
- A patch round is never amended twice, and a rerun of `land` after a partial run changes nothing
  more.
- `landing.py` is a `[review] sensitive` path, so this change runs at full depth.

## Open questions

- ~~Should the first commit write the `.amended` record and the paragraph (one path shared with
  `_amend_patch()`), or should `patch_unamended()` skip rounds that a landing commit already
  holds?~~ Resolved: the first commit writes them, sharing the reading half with `_amend_patch()`
  (spec Design, Alternatives rejected).
- ~~Does a patch round that ended `stop` (not `done`) before the first landing need the same care,
  or does `unbuilt` already keep such a change out of the batch?~~ Resolved: no; `patch_unamended()`
  counts only done rounds, and `unbuilt` shows a stopped one to the person (spec Edge cases).
