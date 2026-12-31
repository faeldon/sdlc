VERDICT: PASS

The tests I ran for this change pass, and every requirement has a test that fails without it. I ran the new and changed tests by name, in the foreground, with 2 workers: 138 passed. I didn't run the whole suite, and I didn't run any `checks.md` check. The gate's record `build/round-1.gate.md` is `GATE: PASS` (`Scope: round`).

## Notes

- **Checks changed after the question.**
  - `test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown` has five cases: `added`, `removed`, `unhashed`, `unasked` and `unchanged`.
  - There is no separate `edited` case, but an edit and an addition fail the same hash comparison.
  - `test_a_batch_that_approves_itself_leaves_out_checks_not_passed` covers the batch that approves itself.
  - `by` values other than `person` and `auto` return None in `checks_unshown()`, so autopilot keeps its rules.
- **Approver's reply.**
  - `test_a_harmless_reply_the_script_didnt_write_clears_nothing` covers an unvouched `HARMLESS`.
  - A reply the script wrote still clears, because `agent --task land-checks` now vouches it before writing, and the older changed-checks tests were updated to match.
- **`grep` joined options.** The `read_only_command` parametrised cases include `grep -rf/etc/passwd`, the `ugrep` form and `grep -rn word src`, which still passes. Joined short options with and without `=` are covered.
- **Line break in a file name.**
  - The tests cover `\n` and `\u2028` end to end, and every character `str.splitlines()` breaks on through the helper.
  - They also check that both `patch` and a train's round refuse the name and write nothing.
  - A `\r` in a name is read as `\n`. The builder's FINDING says this is a pre-existing `_git_z()` problem, and the refusal still catches it.
- **Unreadable ask record.** `test_an_unreadable_ask_record_is_a_stop_that_names_it` covers `patch-verdicts` and `gate --patch`, and the builder says it failed on the old code with `KeyError: 1`.
- **`released_problem`.** `test_the_loops_end_carries_each_closes_released_problem` covers both `done` and `stopped`.
- **Fixture change.** The older begin helpers now ask the landing question before beginning `--by person`. That fits the new rule and changes no test's meaning.
- **`checks.md`.** The change has none, so no acceptance checks need judging.

- NIT: tests/test_train_loop.py: the checks-differ test has no separate `edited` case, though it shares the added and removed path {tests S low}
