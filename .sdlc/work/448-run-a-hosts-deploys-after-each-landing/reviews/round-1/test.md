VERDICT: PASS

I mapped each requirement to its test, read the code behind the tests and the gate record, and ran no test myself. The gate record `build/round-1.gate.md` is green: `./check.sh`, exit 0, "6915 passed, 76 skipped" per the builder's report.

- **R1:** `tests/test_config_resolution.py::test_land_deploy_is_a_known_key_unset_by_default` and `tests/test_skills.py` cover the key. `test_unset_runs_nothing_and_reports_no_deploy` shows no `deploy` key and no record file when it is unset.
- **R2 and R8:** `test_runs_once_from_main_after_the_push_and_before_the_cleanup` covers these.
  - It checks `{id}` and the dropped `!`, the cwd, the order (`["push", "deploy", "cleanup"]`) and a single run.
  - A copy of the record taken while the deploy runs shows `pending`, and a done deploy leaves nothing behind.
- **R3:** `test_a_change_cannot_turn_on_its_own_deploy`. The first change brings the key and runs nothing. The second change runs the deploy.
- **R4 and R5:** `test_the_owed_line_is_read_in_every_shape` has 11 shapes.
  - They cover the exit code, trailing blank lines, trailing spaces, CRLF, a marker on an earlier line, and a marker with nothing after it.
  - They also cover the stderr-versus-stdout fallback and the 300-character cut.
  - It is marked `portable`.
  - `test_an_owed_deploy_lands_and_keeps_its_command` covers the landed change and its record entry.
  - `test_a_failed_deploy_never_runs_twice` covers the rerun, with the log count held at 1.
  - `test_a_hung_deploy_times_out_and_the_close_stands` covers the timeout.
- **R6:** `test_a_refused_push_never_runs_the_deploy` uses a real `pre-receive` hook on a bare remote. It asserts the owed state, the `why` text and an empty log.
- **R7:** `test_a_dropped_change_runs_no_deploy_and_is_never_refused`.
- **R9:** `test_close_refuses_while_another_deploy_is_open` is parametrized over owed, failed and pending. It checks `--check` and the close itself, the wording, and that the base branch tip is unmoved. `test_the_merge_checks_again_under_the_lock` races an entry in after the preview.
- **R10:** `test_deployed_removes_the_entry_and_refuses_none` checks the removal, the refusal with the file's bytes unchanged, `READ_ONLY` and `ALLOW_RULES`.
- **R11:** `tests/test_status.py` checks the Needs you lines and `deploys == []`. `tests/test_board.py` checks the state key, the card built from `st.deploys`, and the repaint key.
- **R12:** `tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it`.
- **R13:** `tests/test_train.py` has a parametrized stop test, `test_a_refused_push_and_an_owed_deploy_are_both_named`, and `test_a_done_deploy_never_stops_the_train`. They assert the exit JSON `deploys`.
- **R14 and R17:** `tests/test_autopilot.py` covers the preview question, `test_land_batch_reads_a_deploy_stop`, the end of the run with no later train, and `test_autopilot_never_answers_a_before_build_step`.
- **R15, R16 and R18:** `tests/test_factory_loop.py` has a parametrized marker-shape test, the person-steps test, a filed-once test and a decided-answer test.
- **R19 and R20:** Ten `checks.md` sections. I read them without running them, as the review rules require.
  - Each greps a short, quoted phrase after squeezing whitespace with `tr -s`, so a rewrap can't break it.
  - Each leaves the tree unchanged and fails on a revert of its doc.
  - The `landing.py` check reads only up to the docstring's closing quotes.

I raised no CHANGE findings.

## Notes

- NIT: tests/test_deploy.py: a deploy command that can't start (the spec's `OSError` path) has no test of its own. The timeout and non-zero exit paths are covered and share the failed branch. {tests S low}
- NIT: tests/test_deploy.py: D2 (a rerun that finds no `pending` entry reports `ran: false` and runs nothing) has no direct assertion. `test_a_failed_deploy_never_runs_twice` shows the second rerun runs nothing, but not what that rerun reports. {tests S med}
- NIT: tests/test_deploy.py: R2's "no stdin" and `host_env()` are not asserted. A stand-in could read stdin or print its environment. {tests S low}
- Well covered: the exit-contract parse, the refusal in `--check`, in the close and under the lock, and the record's life cycle.
- Checks expected to pass: all ten `checks.md` sections.
- Command run: none. I relied on the gate record's `./check.sh`, exit 0, "6915 passed, 76 skipped".
