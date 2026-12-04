---
id: 279
slug: train-resolver-fixes
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 279 — A train's resolver leaves no stray files, and a fixed refusal lets the train go on · plan

> Written by the builder after reading the code: the files it changes, the order of its slices,
> the tests that prove each outcome, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/landing.py`:
  - `cmd_resolve()`'s `--continue` fence: split the strays `_stray()` and the staged check find
    into sed backups (`_sed_backups()`, new: an untracked path that is a conflicted or moved file
    plus `-E`, `-e` or `.bak`) and the rest. A backup is named as one in the refusal's `why` and
    its plain line, with `rm` as the way on; the rest keep today's words.
  - `_train_cleared()`, new beside `_train_fail()`: reads the train afresh and, for a live change,
    clears `failed` (and a `fault` whose cause is `refusal`, which the reading derived from it),
    then writes the train. Called where the step a refusal stops on succeeds: `cmd_resolve()`'s
    `--continue` once the rebase finished, and `cmd_land()` once it made the commit (a stage-test
    landing, or a rerun after a failed commit), never on a `committed` that wrote nothing.
    Reuses `train_names()` (live changes only, so an ejected change, the person's choice, is never
    touched) and `write_train()`.
- `plugins/factory/agents/resolver.md`, `plugins/factory/agents/builder.md`: one sentence each:
  edit with the Edit tool, never `sed -i`.
- `tests/test_train.py`: the two tests below.

## Work order

1. The backup refusal and `--continue` clearing `failed` (one slice: the 262 path end to end).
2. A rerun commit clearing `failed`.
3. The briefs' sentence.

## Tests

- `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on`: a resolution leaving
  `README.md-E` is refused naming it as a sed backup; the train then reads `eject`; with the
  backup removed `resolve --continue` resolves, the change's `failed` is cleared, and the train's
  next reading is not `eject` (bugs 2026-12-04-59, -60).
- `test_a_rerun_commit_that_lands_clears_the_trains_refusal`: a landing commit a hook refuses
  sets `failed` and the reading names `eject`; the hook gone, `land` commits and the next
  reading goes on.

## Rollback

Nothing outside git: a revert restores the old refusal and the sticky `failed`. A train state in
the git common dir written by the new code holds the same keys, so the old code reads it.
