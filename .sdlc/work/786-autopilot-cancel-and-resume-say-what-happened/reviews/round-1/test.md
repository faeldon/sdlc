VERDICT: PASS

Every outcome in the intent has a test or a check that would fail without it. I read the diff and the gate record, and ran only the named autopilot tests.

## Notes
- **Lost cancel:** `test_a_cancel_beside_a_momentary_holder_ends_the_run` has a probe hold the lock and then let go. Without the write-then-retry in `cancel_after_probe()`, the run would stay open and the test would fail.
- **Cancel beside a running loop:** `test_a_cancel_beside_a_running_loop_is_left_for_it` covers the `cancelling` answer.
- **Run ended meanwhile:** `test_a_cancel_finding_the_run_ended_meanwhile_says_so` covers the `CANCEL_ENDED` line and the cancel file's removal.
- **Waiting cancel:** `test_resume_and_run_end_a_run_whose_cancel_waits` covers both `--resume` and `--run`, with an old step still working.
- **State read again under the lock:** `test_resume_and_run_read_the_state_again_under_the_lock` is parametrized over `resume` and `run`.
- **Failed start:** `test_a_start_that_fails_is_said_in_the_loop_log` covers the `loop.log` line.
- **Windows flags:** `test_windows_breaks_away_from_the_job_or_says_it_may_not` covers the breakaway flag and its fallback. The `portable` `test_the_detached_start_runs_a_real_child` starts a real child.
- **Wait length:** `CANCEL_WAIT` and `_cancel_pause` are constants and a function the tests can stand in for, so no test waits on a real clock.
- **Checks in `checks.md`:** I did not run them. Both are greps over the skill's prose for the new sentences. Each would fail on a revert and leaves the tree unchanged. They match across line wraps with `[[:space:]]+`, so a rewrap won't break them.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round --remote`, exit 0.
- **My run:** `pytest tests/test_autopilot.py -k "cancel or resume_and_run or read_the_state_again or start_that_fails or windows_breaks or detached_start"` ran 18 tests, all passed.
