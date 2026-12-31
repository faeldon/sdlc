Both kept changes and the nit are fixed. The full gate (`factory.py check 789`) passed, local and remote, and a rerun on the same code said it had already passed at 05:31:10Z and ran nothing.

## The kept changes

- **C1, a stopped round's edit refused when an amend is rerun.** I removed the floor. A round now takes in a stopped round's edit only while the edit is still uncommitted, meaning it differs between the change's commit and the worktree now. An edit an earlier amend already committed is never taken in again. One the amend didn't reach is read the same way on the rerun, and lands with its round.
  - The reviewer's route to that refusal ran through the amend's untracked-file check. That check also refused a plain R5 case: a file round 1 added, which round 2 then changed, was refused as there before round 2 opened. The check now skips any path a round owns.
  - Only stops before the newest waiting round are read. That cuts how many old stop trees a reading depends on.
- **C6, opening a round told the person to remove a round's edit.** Opening a round (`patch`, and the train's own round opening) now prints `unmade_said` beside `unmade`, in the landing's words. A path a round changed that changed after it ended is named with the round's number and its end tree, to be put back, never removed. `skills/build/patch-round.md` now shows those lines in place of its "until it is removed" text. Changing that side file makes the skills' cases owed, against the spec's "No skill changes"; the reviewers judged R4 outranks that note. The R4 test now opens round 2 with `patch` and checks the words.
- **Nit, `round_owners()` read three times.** A new `put_back_owners()` reads it once for a change put back. `change_entry()`, `_land_readiness()` and a round's opening each hand that one reading to every reader. The `notes.md` line is ticked.

## Tests and the broken runs

- `test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun` (C1): the old floor put back made it red on `['kept.txt'] == []`.
- `test_a_file_an_earlier_round_added_lands_with_the_later_round_that_changed_it` (R5 with an untracked file): the untracked-file skip removed made it and both untracked R6 cases red, refused as "there before patch round 2 opened".
- `test_a_stopped_rounds_edit_an_amend_took_in_is_taken_in_once` (the uncommitted limit): with take-ins no longer limited to uncommitted paths, it went red when round 3's `.amended` named `kept.txt` beside `patched.txt`.
- The R4 test's opening check (C6): plain "remove it" words in place of `unmade_said()`'s made all four cases red.
- `test_land_check_reads_a_changes_round_owners_once` (the nit): before the fix it counted three reads. With `change_entry()` passing no reading, it went red the same way.

The code was restored after each break and the tests re-ran green.

## Other edits

- My helper is named `_landed_put_back()`, because `train.py` already has a `_put_back()`.
- The stage check moved into that helper. The stage registry in `tests/test_stage_lifecycle.py` lists it in place of `unmade_edits`.
- Two tests stand in for `_unreviewed_at_test()` with lambdas; they now accept `owners=None`.
- The README paragraph now says a round's opening uses the landing's words, and that a take-in is of edits still uncommitted. The `checks.md` check still exits 0.

## Evidence

- New tests, red before the code: 7 failed (`KeyError: 'unmade_said'`, the strays refusal, `['kept.txt'] == []`, three reads counted).
- After the code: those plus the placement tests, 62 passed. `test_a_stopped_rounds_edit_an_amend_took_in_is_taken_in_once`: 1 passed.
- `tests/test_skills.py tests/test_output_checks.py`: 831 passed.
- `test_land_base.py`, `test_patch_round.py`, `test_train_patch.py`, `test_patch_lifecycle.py` and `test_modules.py` with `-n 1`: 467 passed and 1 failed (`_put_back` defined in `train.py` too). After the rename, `test_modules.py` passed 244.
- First full gate: red, 5 failed of 3,418: the 3-argument stand-ins and the stage registry. After those fixes, the failing tests re-ran 61 passed.
- Second full gate: remote run 52908297601 passed, and `✔ Validation passed`.
- `ruff check` and `ruff format --check` over `plugins` and `tests`: clean.
- Docs search: `git grep -n '"unmade"\|`unmade`\|unmade_said'` over `plugins`, `scripts`, `tests`, `docs` and `README.md` found only `patch_round.py`, the side file and the tests. The side file and both docstrings in `patch_round.py` now name `unmade_said`.
