---
id: 789
slug: a-patch-round-owns-only-its-own-edits
kind: plan
created: 2026-12-31
updated: 2026-12-31
---

# 789 — A patch round owns the edits it made, no more and no fewer · plan

> The builder's plan for the factory build: what changes where, in the order built, and what proves
> each requirement.

## Files to change

- `plugins/factory/scripts/patch_round.py`: `_record_patch_end()` writes `DONE-TREE:` for every
  done round, refusing a done whose tree git can't write, and `STOP-TREE:` on a stop when it can.
- `plugins/factory/scripts/factory.py`: `PATCH_STOP_TREE_RE` beside `PATCH_DONE_TREE_RE`.
- `plugins/factory/scripts/landing.py`: `round_owners()`, the one reading of which round owns each
  path, with `_tree_paths()` and `_stop_tree()`; `_patch_item()`, `patch_unreviewed()`,
  `_patch_plan()` and `_amend_patch()` take it; `unmade_edits()` counts against it;
  `unmade_said()` words a path changed after its round (`AFTER_SAID`) apart from 780's.
- `plugins/factory/README.md`: the patch-round paragraph, the `done` and `stop` rows, the records
  list's `build/patch-<k>.done.md` entry.
- `tests/test_patch_round.py`, `tests/test_land_base.py`, `tests/test_train_patch.py`: the tests
  R1–R11 name.
- `checks.md` (new): *A round's ownership in the README* (R12).

## Work order

1. The records (R1, R2), tested on their own.
2. The reader and its readers (R3–R10), tested through `land-check`, `land` and the amend.
3. The put-back case (R11), through a real train's eject.
4. The README and its check (R12).

## Tests

R1, R2: `tests/test_patch_round.py`. R3–R10: `tests/test_land_base.py`, the names the spec gives.
R11: `tests/test_train_patch.py`. R12: `checks.md`.

## Rollback

`git revert` of the change's commit. Done and stop records written meanwhile keep their
`DONE-TREE:` and `STOP-TREE:` lines, which the reverted code reads (or, a stop's, ignores) as
before.
