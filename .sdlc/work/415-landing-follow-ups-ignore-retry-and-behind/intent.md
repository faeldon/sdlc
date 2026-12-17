---
id: 415
slug: landing-follow-ups-ignore-retry-and-behind
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:49Z
updated: 2026-12-17
shipped: 2026-12-17
idea: [2026-12-17-2, 2026-12-08-31, 2026-12-15-5]
depends_on:
serves: [O3]
origin: self
closes: [384]
---

# 415 — Three landing follow-ups: the staleness signal honours the base's ignore, a retried fix keeps its note, a far-behind change is brought up to date once

## Problem

Three gaps in the factory's landing (`plugins/factory/scripts/landing.py`), each left by an earlier
change or reported from a host:

- **The review-staleness signal still counts files the base ignores (2026-12-17-2).** 405 made the
  untracked and dirty checks before `commit`, `stack` and the record's amend leave out what the
  base branch ignores. But `land_unreviewed()` (line ~844), through `factory._tree_hashes()` and
  `_changed_with_fork()`, still counts such a file as "changed since its last review", and the
  build round's snapshot records it. So a gate's output written before the commit takes an `auto`
  landing away, and a relanded change carrying that output goes to the person.
- **A retried `land-fix --commit` loses the "Fixed while landing" paragraph (2026-12-08-31).** If
  `_say_fixed()` (line ~2724) fails, or the process dies, after `_amend_record()` has amended the
  fix in, a rerun of `land-fix --commit` (`cmd_land_fix()`, line ~2595) finds nothing changed and
  takes the already-made path, so the paragraph naming the fix is never added to the change's
  commit.
- **A far-behind change resolves the same conflicts in every train (2026-12-15-5, #384).** A change
  past `[land] behind` gets only the `behind` signal from `land-check`; `train --begin` stacks it as
  it is, so each train resolves the same conflicts again through the resolver and meets the base's
  newer rules (a test it added, an ignore line) for the first time at the gate. And the resolver
  once read a side that deleted lines as "keep both", keeping a test the base had deliberately
  removed, caught only by a later review.

## Outcome

- `land_unreviewed()` and the round snapshot leave out a path the base branch ignores, by the same
  rule 405 uses (`_base_ignored()` or its helper), so gate output never counts as an unreviewed
  change; a path the base doesn't ignore counts as today.
- A rerun of `land-fix --commit` after the fix was amended in but before its paragraph was written
  adds the paragraph, once; a rerun after both were written adds nothing.
- A change past `[land] behind` is brought up to date on the base (through `fresh`, as a build's
  start does) before the train's first stack, so its conflicts are resolved once, by the person's
  way if git can't settle them; the landing's question says so for such a change.
- The resolver's brief says a side that deletes lines is a deletion to keep, never a "keep both".
- Tests pin each: gate output under a base-ignored path not counted as unreviewed; a retried commit
  adding its paragraph once; a behind change brought up to date before its first stack.
- `./check.sh` passes.
- **Moves O3:** fewer landings handed to the person, and fewer repeated conflicts per train.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_unreviewed()`,
  `cmd_land_fix()`, `_say_fixed()`, `train --begin` or `land-check`), possibly
  `plugins/factory/scripts/factory.py` (`_tree_hashes()`, `snapshot`), `plugins/factory/agents/resolver.md`,
  the land skill and README where they describe `behind`, and `tests/test_land.py`/`test_train.py`.
- **Downstream:** every landing, by hand or by autopilot.
- **Contracts:** `landing.py` is on `[review] sensitive`; `fresh` moves only the change's own
  branch, never stashes, merges or forces, and prints its undo; the landing's yes approves what its
  question names, so bringing a change up to date must be named there.

## Constraints

- No file is deleted by the landing; an ignored path is only not counted.
- A conflict `fresh` can't settle is refused as `fresh` refuses one today, never resolved by an
  agent before the person's yes.
- The base's ignore rules are read from its committed tree (405's rule).

## Open questions

- Should a far-behind change be brought up to date by `land-check` (before the question, as
  `fresh` is a named write before a WAIT) or by `train --begin` (after the yes)? The builder picks
  the one whose question names it truthfully and says why in `plan.md`; if neither fits without
  changing what the landing's yes approves, it raises a blocking decision.

## Approach

Filter `land_unreviewed()`'s and the snapshot's paths through 405's base-ignore helper. In
`cmd_land_fix()`'s already-made path, check whether the change's commit already carries the "Fixed
while landing" paragraph for this fix and add it when it doesn't. Run `fresh` for a change past
`[land] behind` at the point the open question settles, with the question naming it. Add the
deletion rule to `resolver.md`. Tests for each.
