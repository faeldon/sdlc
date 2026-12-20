---
id: 480
slug: patched-change-lands-in-one-step
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 480 — A change with a done patch round lands in one commit step · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/landing.py`:
  - `_patch_item(root, folder, k, ask)` (new): the reading half of `_amend_patch()`, for one round.
    Its paths (`factory._patch_diff()` against the ask's `BASE-TREE`, kept to tracked or existing
    paths), its `_patched_line()`, its `.amended` record path and text. Or the reason it can't, in
    `_amend_patch()`'s words.
  - `_patch_plan(root, folder)` (new): `_patch_item()` for each round in `patch_unamended()`, read
    up front for the first commit, where nothing is staged between one round and the next.
  - `_write_amended(root, folder, item)` (new): vouch (`factory._vouch()`) then write one planned
    `.amended` record. Shared by both paths.
  - `_amend_patch()`: calls `_patch_item()` per round inside its loop, as it read each round
    before (so a round is still read after the one before it is staged), and `_write_amended()`.
    It keeps its own untracked check, its HEAD check and its amend. Its docstring says it is the
    put-back's path.
  - `patch_amended(root, folder)` (new): the done rounds whose `.amended` record is vouched, the
    complement of `patch_unamended()`, which `land_message()` reads.
  - `_land_step()`'s `stage: test` branch: plans right after `_ship_args()`, before `_set_impact()`
    (every refusal before the first write), and writes the records after `_dispose()`, before
    `_record_land("ship")`. Ship stages the change's folder whole, untracked files included
    (`sdlc.py`'s `cmd_ship()` docstring), so the record goes into the commit with no extra staging.
  - `land_message()`: one `Patched (patch-<k>): …` paragraph per done round whose `.amended`
    record is vouched, oldest first, after the unreviewed paragraph and before the trailers.
  - `patch_unamended()`'s docstring: true of any change, not only a put-back one.
- `tests/test_land.py`: R1+R2's and R4's tests, plus a helper that runs a patch round at
  `stage: test`.
- `tests/test_train.py`: R3's test, driving `train --run` (`_loop()`) over such a change.
- `plugins/factory/README.md`: R6's sentence, beside the put-back amend's.
- `.sdlc/work/480-patched-change-lands-in-one-step/checks.md` (new): R6's acceptance check.

## Work order

1. **The first commit carries the record and the paragraph (R1, R2).** First the test, red on
   today's code. Then `_patch_plan()` and `_write_amended()`, `_amend_patch()` moved onto them,
   the `stage: test` branch's two calls, and `land_message()`'s paragraph. Run R1's test and the
   put-back test (R5) by name.
2. **A refused commit keeps the paragraph on rerun (R4).** Its test. The message reads the
   records alone, so this should be green from slice 1. Watch it pass, and confirm it covers the
   `_commit_failed()` branch.
3. **The train lands it without stopping (R3).** Its test, red on today's code with the "twice in
   a row" stop. Green from slice 1.
4. **The README and the check (R6).** The sentence and the `checks.md` section, then run the
   check.

## Tests

- R1, R2: `tests/test_land.py::test_a_patch_round_done_before_the_first_landing_goes_into_its_commit`.
- R3: `tests/test_train.py::test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping`.
- R4: `tests/test_land.py::test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun`.
- R5: `tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit`, with
  its assertions unchanged.
- R6: `checks.md`, *Factory README names the first-commit patch*.

## Rollback

`git revert` undoes the code. A change landed under this code keeps its `build/patch-<k>.amended`
record and its paragraph in history, and the old code reads both as an already amended round, so
nothing has to be undone by hand.
