---
id: 416
slug: train-tests-build-each-setup-once
tier: 1
impact: none
stage: shipped
created: 2026-12-17
opened: 2026-12-16T22:51Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-16-2
depends_on:
serves: [O3]
origin: self
---

# 416 — The train tests build each setup once

## Problem

`tests/test_train.py` is 35% of the suite's serial time (1,334 s of 3,805 s in the 2026-12-15
one-worker run), all of it in tests that build a scratch repo and drive a train. A read of every
test on 2026-12-16, each claim checked by a second reader, found repeated setup rather than
repeated assertions: about 289 s serial, about 50 s of a 7-worker gate. Every factory gate and
every landing pays for it.

- **One green train of three, driven four times** (`test_a_green_train_of_three_gates_once`,
  `test_each_landed_change_records_its_place_in_the_train`,
  `test_a_driven_train_reads_git_within_its_bound`,
  `test_a_driven_trains_steps_read_git_within_their_bound`): one drive serves all four, about 58 s.
- **"Three changes, begin, drive to the first close", built four times**
  (`test_a_train_stacks_each_change_on_the_one_before`, `test_a_reading_asks_git_each_question_once`,
  `test_a_stopped_train_puts_every_unlanded_change_back`, `test_a_stopped_trains_rows_name_it`):
  about 38 s.
- **The red-tip train of three, driven three times**: `test_an_ejection_is_recorded_and_amended_in`
  can ride on `test_a_red_tip_ejects_the_change_at_fault`, and
  `test_an_ejection_that_cant_be_recorded_still_ejects` needs only two changes; about 30 s.
- **Refusals of `resolve --continue` that leave the rebase untouched** each pay a fresh 7 s walk to
  the conflict, and can run in sequence in one repo, as `test_a_resolution_outside_its_files_is_refused`
  already does: the four cases of `test_a_staged_path_the_replayed_commit_doesnt_own_is_refused` and
  the two sed suffixes; about 28 s.
- **Tests that build more changes than they assert about**: the two land-it-again tests
  (`test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh`,
  `test_a_kept_change_lands_through_a_fix_at_its_next_landing`) and
  `test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change` need two changes, not
  three; `test_no_build_runs_unless_a_change_calls_for_it` needs one a case, not two; about 40 s.
- **Folds**: `test_a_train_of_three_lands_as_three_closes` into
  `test_a_rerun_resumes_the_train_and_a_second_refuses`; `test_train_run_makes_the_stored_fix_once`
  with `test_a_fix_the_gate_needs_is_made_before_the_gate`, keeping the red-until-fixed check; the
  gate half of `test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it` into the replay
  test; the count of `test_a_driven_train_of_two_starts_few_git_processes` onto
  `test_the_step_memos_change_no_step`'s memo-on run; in
  `test_a_staged_modify_delete_resolution_lands`, one case driven to done and a clean status asserted
  in the others; about 95 s.

Left out on purpose: the walk to a stack conflict is built 43 times (about 305 s), but copying a
snapshot of that repo is unproven, since the records ledger in the git common dir must vouch for a
copy.

## Outcome

- Each group above is merged as described, so `tests/test_train.py`'s summed durations with one
  worker drop by roughly the ~289 s the read found (the figure is a target, not a pass mark).
- Every assertion survives, in the test that now holds it, and every requirement id a docstring
  cites stays named in that test's docstring.
- No fixture is shared between tests: each test still builds its own repo, so nothing here leans
  on a session-scoped fixture.
- At least one train of several changes still lands to done on a base with no `[commands] check`.
- A renamed or removed test is updated wherever it is named (`tests/in_process.py`'s
  `REAL_PROCESS_TESTS`, `tests/test_records_ledger.py`, docs).
- `notes.md` records the file's summed durations with one worker and the whole suite's wall, before
  and after.
- `./check.sh` passes.
- **Moves O3:** a shorter gate on every factory round and landing, so fewer waits behind the
  machine's slots.

## Affected

- **Area:** the train tests.
- **Files & components:** `tests/test_train.py`, and wherever a renamed test is named
  (`tests/in_process.py`, `tests/test_records_ledger.py`, docs).
- **Downstream:** every gate's wall time; no shipped code changes.
- **Contracts:** each test builds its own scratch repo; requirement ids cited in docstrings stay
  traceable.

## Constraints

- No production code changes; tests only.
- No assertion is dropped or weakened; a merged test may only add checks.
- No fixture shared across tests, and no repo snapshot copying.

## Open questions

- None: the read named each merge. If a merge turns out to change what a test proves, the builder
  keeps the tests apart and says why in `notes.md`.

## Approach

Work group by group through `tests/test_train.py`: merge the tests that drive the identical train
into one test that drives it once and makes every assertion; shrink the tests that build extra
changes; run the `resolve --continue` refusals in sequence in one repo; fold the pairs named. Keep
every requirement id in the docstring of the test that now holds its assertion, update
`REAL_PROCESS_TESTS`, `test_records_ledger.py` and docs for any test renamed or removed, and measure
`--durations` with `-n 0` on the file and the full suite's wall before and after into `notes.md`.
