---
id: 761
slug: a-landing-knows-what-was-reviewed-and-what-moved
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T23:43Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-16, 2026-12-31-17, 2026-12-31-18]
depends_on:
serves: [O6, O3]
origin: self
fixes: [2026-12-31-16, 2026-12-31-17, 2026-12-31-18]
---

# 761 — A landing signals every edit no reviewer read, and takes a conflict's edit to the file its lines moved to

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three checks at a factory landing go by the wrong thing.

- **A reviewed patch round clears the signal for edits its reviewers never saw** (`2026-12-31-16`). An edit made
  by hand after the last review is signalled as `changed since its last review`. When a later patch round on
  another file is reviewed, the signal goes. `land_unreviewed()` takes that round's snapshot of the whole tree
  as reviewed, though its reviewers were told to read only what the round changed. The batch can then approve
  itself with code no reviewer read. `patch_unreviewed()` has the same fault on a change a train put back.
- **A landing refuses a correct resolution when a file was split** (`2026-12-31-17`). One change moves part of a
  file into a new one, and the change stacked on it edits the moved lines. Only the old file conflicts. The
  resolver carries the edit to the new file, where the lines now live, and `resolve --continue` refuses it as
  `edited outside its conflicted files`. The person then has to undo a correct resolution by hand. This
  happened on 2026-12-31, when 691 split the landing tests and 747 edited three of the tests it moved. 741
  fixed the same thing for a file one side deleted, but a split file still exists, so it isn't covered.
- **A patch round's limit on failed gates trusts a file the script doesn't check** (`2026-12-31-18`). A round
  should stop at its third failed gate. `patch-verdicts` first compares the fixes counted in
  `build/patch-<k>.fixes` with the failures. With extra words in that file, each failure gets another gate run
  on the same code, so a flaky check can be retried until it passes. No normal run writes extra words, and the
  failures themselves are in the gate's own protected record.

- **Moves O6:** no batch approves itself with an edit no reviewer read, or with a check retried past its limit.
- **Moves O3:** a landing no longer stops for the person because a file was split.

## Outcome

- A path edited after its last review stays in the `changed since its last review` signal until a review reads
  that edit. A reviewed patch round on other files doesn't clear it.
- A reviewed patch round clears a path only when the round changed that path and opened on content already
  reviewed. When it opened on an unreviewed edit, the path stays signalled, since the round's reviewers saw only
  what the round added.
- Both hold at `stage: test` and on a change a train put back with its landing commit made.
- When a conflicted file had lines moved out of it to another file, by the change below or by the one being
  stacked, the resolver may edit the file those lines went to. Its prompt names that file, and
  `resolve --continue` accepts and stages it. The landing's reviewers read that edit with the rest of the
  resolution.
- An edit to any other file is still refused, as is one to a file that the same commit changed but moved no
  lines to.
- A patch round, a person's or a landing train's, stops at its third failed gate whatever
  `build/patch-<k>.fixes` holds.
- With no unreviewed edit, no split file and no extra words in that file, every landing reads as it does today.
- Each case has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds no setting, command or question. It adds one case to what the resolver is told and may edit, beside the
deleted file's. Telling the resolver never to follow a moved line would need no code, but the edit would then be
lost or put back in a file that no longer holds the lines. Letting it edit any file the landed commit changed
would be simpler, but it would let through edits that have nothing to do with the conflict.

## Affected

- **Area:** a factory landing's review signals, its conflict resolution, and a patch round's gate limit
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_unreviewed()`, `patch_unreviewed()`,
  `patch_snapshot()`), `factory.py` (beside `deleted_sides()`, and the resolver's prompt), `train.py`
  (`resolve --continue`'s fence), `patch_round.py` (`patch_verdicts()`, `_train_verdicts()`),
  `prompts/train-resolve.md`, `agents/resolver.md`, their tests, and the factory README where it describes these
- **Downstream:** `land-check`, `train --run` and autopilot, which read these
- **Contracts:** the script, not the prompt, holds a resolution to its files; a record counts only while the
  records ledger vouches for it; a batch with a risk signal never approves itself

## Constraints

- When it can't be told whether a path was reviewed, it is signalled. A round whose ask record or opening tree
  can't be read clears nothing.
- A file is let through only on evidence that lines left the conflicted file and arrived in it. A few common
  lines, such as blank ones or lone brackets, are no evidence.
- The resolver's edits to a file let through this way are recorded and reviewed as the deleted file's are.
- The conflicts 741 covers keep today's behaviour and tests.

## Approach

1. **Work out what was reviewed path by path.** Start from the newest complete build round's snapshot. Then
   take each done and reviewed patch round in order. For each path it changed between its `BASE-TREE` and its
   snapshot, take its content as reviewed only when the path's content in `BASE-TREE` was already reviewed. An
   unreviewed round adds nothing. `land_unreviewed()` compares the worktree with the result.
2. **Use the same rule in `patch_unreviewed()`**, in place of skipping every round older than the newest reviewed
   one. `test_a_put_back_changes_unreviewed_patch_is_a_signal` pins today's rule in its last case, a reviewed
   round on a file that an unreviewed round had just changed. That case becomes a signal, on purpose.
3. **Find where a split file's lines went.** Beside `deleted_sides()`, read each file both sides changed. When a
   commit on one side took lines out of it and added the same lines to another file, that file is one the
   resolver may edit. Read both sides, so it doesn't matter which change made the split.
4. **Tell the resolver and widen the fence by those files only.** Add a part to `train-resolve.md` and a line to
   `resolver.md` like the deleted file's, and pass the files through the same path in `resolve --continue`:
   allowed, staged, and recorded as carried.
5. **Read the limit first.** In `patch_verdicts()` and `_train_verdicts()`, check the failed attempts in the gate
   record against `PATCH_FIXES` before the count in `build/patch-<k>.fixes`.
6. **Tests first**, one for each bug's own *How to see it*, then: a round that opened on an unreviewed edit; an
   unreadable opening tree; a split made by either side; a file the splitting commit changed but moved nothing
   to; and the limit in a person's round and in a train's.
