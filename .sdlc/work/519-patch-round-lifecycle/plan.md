---
id: 519
slug: patch-round-lifecycle
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 519 — A patch round's states are declared once, and every reader of them, the landing first, handles each · plan

> Written by the builder from the approved spec, after reading the code it changes.

## Files to change

- `scripts/run_records.py`: `PATCH_LIFECYCLE`, a plain constant above `patch_reading()`.
- `plugins/factory/scripts/landing.py`: `unbuilt_signals()` reads its guard from the declaration
  and clears kept lines by done rounds alone (reusing `factory.done_patches()`);
  `_unreviewed_at_test()` gives a put-back change's unreviewed patch paths through a new
  `patch_unreviewed()`, which reuses `patch_unamended()` and `_patch_item()`; `_patch_item()`
  itself leaves out an untracked file the base ignores, so the signal, the `.amended` record and
  what is staged are one list, at the first landing commit too, and `_amend_patch()` no longer
  calls such a file, left by an earlier round's amend, a stray; the `REVIEWED:` reading comes out of `patch_snapshot()` as `_patch_reviewed()`, so both share it.
- `plugins/factory/scripts/patch_round.py`: `patch_kept()` counts only done rounds' ask records.
- `scripts/sdlc.py`: `patching_step()` beside `decide_step()`; `_close_line()` says it; `status`'s
  ready loop reads `patch` for a put-back change with the records ledger.
- `scripts/board.py`: `next_action()` takes the words from `sdlc.patching_step()`.
- `tests/test_patch_lifecycle.py` (new): the declaration, its transitions, the reader table, the
  finder and the landing guard.
- `tests/test_land.py`: R1, R2, R3 (the last step of
  `test_land_check_signals_or_excludes_a_kept_change` replaced by the walk) and R5.
- `tests/test_patch_round.py`: R4. `tests/test_board.py`: R7 and R8.
- `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md` (Step 1),
  `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`: R15, with
  `.sdlc/work/519-patch-round-lifecycle/checks.md` as its check.

Not changed: `autopilot.py` (it already holds and weighs `unbuilt`), `patch_state()`,
`patch_reading()`, `SIGNAL_KINDS`, and what `patch` and `patch-verdicts` write.

## Work order

1. **The landing's guard**: the declaration, then `unbuilt_signals()` reading it: a running round's
   signal first, a stopped one's as it was, any other state named. Kept lines clear on a done round.
2. **The lines are offered again**: `patch_kept()` by done rounds, without which slice 1's signal
   could never clear after a stop.
3. **A put-back change's unreviewed patch**: `patch_unreviewed()`.
4. **`status` and the board**: `patching_step()`, both callers, and the `patch` reading in `status`.
5. **What holds the readers to it**: `tests/test_patch_lifecycle.py`.
6. **The docs**, and `checks.md`.

## Tests

- R1: `test_land.py::test_a_running_patch_round_is_a_wait_at_the_landing`.
- R2: `test_land.py::test_auto_never_lands_a_change_being_patched`.
- R3: `test_land.py::test_land_check_signals_or_excludes_a_kept_change`, its walk.
- R4: `test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it`, and
  `::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them`.
- R5: `test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`,
  `::test_a_patch_amends_in_a_tracked_file_the_base_ignores` and
  `::test_a_first_landing_names_no_patched_path_the_base_ignores`.
- R6: the existing signal tests, unedited but for R3's step.
- R7, R8: `test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round`.
- R9 to R13: `test_patch_lifecycle.py`, a test or two each.
- R14: the gate. R15: `checks.md`, `The docs name a running patch round`.

## Rollback

`git revert` undoes all of it: no record's shape changes and nothing new is stored. An ask record
written after this change may name a landing round an earlier stopped one also named; the code
before it reads that as it reads any ask record.
