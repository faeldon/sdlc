I added the five missing tests and changed no code outside `tests/`. Each new test passes on today's code. I also reverted the code each one guards by hand and saw it fail, then restored it. None of them turned up a broken rule.

**What each test does** (one per nit):

1. **Upgraded round** (2026-12-04-35), `tests/test_factory_loop.py`: `test_person_steps_start_at_the_upgrade_round`. The run is upgraded at round 2, and a person's step from the Tier 1 round 1 is left out. With the upgrade term removed from `person_steps()`, the old step came back and the test failed.
2. **Git's lock** (2026-12-04-58), `tests/test_train.py`: `test_only_a_landing_commands_own_words_meet_gits_lock`. A failed `land` mentioning `index.lock` counts as the lock; a red `gate` or `accept` saying the same never does. A `problem` naming the lock does count. In a train run, a red gate is tried once and the train goes on. It failed under each of two reverts: dropping the gate/accept exclusion, and dropping `problem` from `_met_lock()`.
3. **Answered round** (2026-12-04-62), `tests/test_prompts.py`: `test_an_answered_round_tells_the_mismatch_to_its_own_reviewers`. The run has `code` and `test` reviewers, but the answered round names only `test`, so `test` is the one told about a version mismatch. Reading the run's own reviewer list instead told `code`, and the test failed.
4. **Handback track** (2026-12-04-63), `tests/test_board.py`: `test_a_handback_step_fills_the_track` no longer writes `decision.md`, so only the step record fills the track. With `handback` taken out of `board.py`, the board shows no track and the test fails.
5. **Ejection stays ejected** (2026-12-05-4), `tests/test_train.py`: two tests with a shared setup. The person's real `train --eject` puts the rebase back, so it clears the refusal and aborts the rebase. A `resolve --continue` after it can never finish, so whether a finished resolve would undo the ejection can't be tested through the real commands alone.
   - `test_an_ejected_change_stays_ejected_after_resolve_continue` follows the nit as written: eject, then `resolve --continue`. The resolve refuses, the train's entry for the change is unchanged, and the change is still listed as ejected.
   - `test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry` edits the train state by hand to mark the change ejected while its rebase is still running. This is the only way to get a resolve that finishes on an ejected change. The resolve then succeeds and the entry stays exactly as it was.

   With the live check removed from `train_names()`, both fail. The first one also catches the refused resolve writing a refusal onto the ejected change.

Only test 2 is marked `portable`; the tests beside 1, 3 and 5 aren't, and test 4 sits in a test that already was. `plan.md` is written, and its slice 5 now explains why it became two tests. Nothing was left in `notes.md`. I didn't write a `checks.md`, since every rule here is pinned by a test in the suite.

**Named runs:** all 10 tests (the new ones plus their neighbours) passed. Ruff check and format-check on the four test files are clean. After a final reformat I reran the lock test, which still passes.

No decisions raised this round.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports tests/test_board.py::test_a_handback_step_fills_the_track tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_prompts.py::test_a_version_mismatch_reaches_one_reviewer_as_a_change tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry tests/test_train.py::test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on
$ uv run --group dev ruff check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_train.py tests/test_prompts.py tests/test_board.py tests/test_factory_loop.py && uv run --group dev pytest -q tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock

Round 1's gate failed because my new helper `_entry` in `tests/test_train.py` reused the name of an existing `_entry` (line 409). Python kept only the later one, so `test_the_question_says_the_batch_is_stacked_and_gated_once` called my two-argument version and hit a `TypeError`. I renamed mine to `_train_entry` and updated its four uses in the two ejection tests. No other duplicate top-level function names exist in the four test files I changed.

Ruff didn't catch it because the first `_entry` was already used before the second one replaced it, and ruff's rule only flags redefining a name that hasn't been used yet. Nothing was added to `notes.md`.

**Named run:** the gate's failing test and the two ejection tests now pass (3 passed). Ruff check and format-check on `tests/test_train.py` are clean.

I also started the full suite through the gate slot. With a load average near 97 (another change's gate and landing were running alongside), it got past 91% with no failures but didn't finish within the time limit, so I'm not citing it. The script's gate reruns the whole suite anyway.

No decisions raised this round.

## Evidence

$ uv run --group dev pytest -q tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
$ uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
