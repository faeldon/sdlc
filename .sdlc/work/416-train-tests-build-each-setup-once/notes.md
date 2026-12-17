# Notes

## Left for later

- [x] `tests/test_surface.py::test_growth_reads_each_release_tag` failed once in round 1's gate: → seed: 2026-12-17-14
  its first `git add -A` in its own scratch repo exited 128 (stderr not in the gate's tail). It
  passes by name, and the next full gate passed with nothing changed, so it reads as a flake
  under load, outside this change's file. Worth a look if it recurs.

## Where each test went

- `test_a_green_train_of_three_gates_once` holds R5, R17
  (`test_each_landed_change_records_its_place_in_the_train`), 310 R2
  (`test_a_driven_train_reads_git_within_its_bound`) and 326 R6
  (`test_a_driven_trains_steps_read_git_within_their_bound`): one drive, `strict=True`, one
  `git_calls()` list that both the reading spans and the step counts slice.
- `test_a_train_stacks_each_change_on_the_one_before` holds R1, 310 R1
  (`test_a_reading_asks_git_each_question_once`: one more reading at the first `close`), then
  `--stop` and R11 (`test_a_stopped_train_puts_every_unlanded_change_back`) and 180 R4/174 R4
  (`test_a_stopped_trains_rows_name_it`).
- `test_a_red_tip_ejects_the_change_at_fault` holds R6, R7 and 174 R4
  (`test_an_ejection_is_recorded_and_amended_in`); `test_an_ejection_that_cant_be_recorded_still_ejects`
  builds two changes.
- `test_a_rerun_resumes_the_train_and_a_second_refuses` holds R19 and R9
  (`test_a_train_of_three_lands_as_three_closes`): the train of several changes that still lands
  to `done` on a base with no `[commands] check`.
- `test_train_run_makes_the_stored_fix_once` holds 147 R9 and 154
  (`test_a_fix_the_gate_needs_is_made_before_the_gate`): its check is now `grep -qx AA aa.txt`,
  red until the fix, and it steps by hand to the `fix` reading before the loop.
- `test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` holds 289 R6, R7 and the gate
  half of 289 R5; the review half stays, renamed `test_a_review_ejection_drops_its_resolution`.
- `test_the_step_memos_change_no_step` holds 326 R5 and 385 R11
  (`test_a_driven_train_of_two_starts_few_git_processes`): `TRAIN_GIT_BOUND` is counted on its
  memo-on run, with `git_calls(children=True)` taken after its repo is built and before `--begin`,
  as the removed test took it.
- `test_a_staged_path_the_replayed_commit_doesnt_own_is_refused` (four cases) and
  `test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on` (two suffixes) run their
  cases in turn in one repo, no longer parametrized. Each case's own last check (undone, the
  resolution goes through) can only run once, at the end, since it finishes the rebase; in its
  place each case now asserts that undoing it brings the worktree's status, less the change's own
  folder, back to what it was before the first case, which is the state the final `--continue`
  is shown to finish from. An added check, not a weaker one.
- `test_a_staged_modify_delete_resolution_lands` asserts a clean status in all four cases and
  drives `UD`/`staged` to `done`; `test_a_modify_delete_conflict_reaches_the_resolver_and_lands`
  still drives both edited orders to `done`.
- `test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh`,
  `test_a_kept_change_lands_through_a_fix_at_its_next_landing` and
  `test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change` build two changes. The
  last asserted "1 and 3 land" and two closes; on two changes that is "1 lands" and one close.
  What change 3 showed (a change after the ejected one re-stacks and lands) is
  `test_a_kept_landing_change_ejects_only_its_change`'s, as `test_failing_acceptance_checks_as_stacked_eject_only_that_change`
  already notes; the docstring now points there.
- `test_no_build_runs_unless_a_change_calls_for_it` builds one change a case.

No other file names a removed or renamed test: `tests/in_process.py`'s `REAL_PROCESS_TESTS`,
`tests/test_records_ledger.py` and the docs name none of them (`git grep`); only the register's
seed text does, which is history.

## Timings

Measured 2026-12-17 on a machine other builds were sharing, one run each, so read these as
rough figures. "Before" is `HEAD`'s `tests/test_train.py` (at `317d1296`), timed beside this
change's file in the same session.

**The file, one worker** (`pytest -n 0`, in three chunks of the collected ids each under the
shell's timeout, the junit XML's per-test `time` summed):

| | tests | summed durations |
|---|---|---|
| before | 288 | 567.0 s |
| after | 274 | 471.5 s |

That is −95.5 s (−17%). (The after run still held `test_a_reading_asks_git_each_question_once`,
4.7 s, whose assertions had already moved into the stacking test; it was removed after the run
and its time is taken out here.) The tests this change touched went from 191.8 s to 96.0 s; the ones it left
alone took 375.2 s and 375.6 s, so the two runs compare fairly. By group: green train 28.0 → 7.2 s,
first close 19.0 → 5.3 s, red tip 20.9 → 10.8 s, `--continue` refusals 17.2 → 6.5 s, shrinks
34.2 → 20.1 s, folds 72.5 → 46.1 s.

The intent's ~289 s was read from the 2026-12-15 run (1,334 s for the file). Since then 396 (git
started by `posix_spawn` in the tests) has made the whole file about 2.3 times faster, and these
merges save about the same share of the touched tests (half) as the read expected. The figure
was a target, not a pass mark.

**The whole suite, the gate's share** (`factory.py check 416`, `./check.sh` under the gate's
slots; pytest's own wall, then `time`'s):

| | passed / skipped | pytest wall | real | user + sys |
|---|---|---|---|---|
| before | 6,381 / 76 | 440.0 s | 442.6 s | 2,204 s |
| after | 6,368 / 76 | 453.1 s | 456.2 s | 2,166 s |

The gate's wall time didn't measurably change: −38 s of CPU, but +13 s of wall in one run each
on a loaded machine, which is within the noise. Since 396 the suite's wall depends on contention
more than on these tests' serial time, so the ~50 s gate saving the read expected didn't show in
a single pair of runs. Several alternated runs on a quiet machine would be needed to settle it.
