VERDICT: PASS

## Notes

**End-to-end path:** I reran my earlier scratch-repo script against this worktree's `sdlc.py` after the rebase, with `timeout = 2` committed on the base branch. It matched the spec:

- **Limits:** `checks` gave `2, timeout_set: false` for the default and `10, true` for a check with its own line.
- **Mixed run:** `sleep 4` was `timed_out: true`, `exit: null`, `passed: false`. `sleep 3` passed under its raised limit. A check that printed `timed out after 2s` and exited 1 was `timed_out: false`, and so was the whole run.
- **Only a timeout:** the run's `timed_out` was true.
- **Uncommitted config:** raising the limit without committing it had no effect.
- **Bad value:** `timeout = 0` warned with the range, and the limit stayed 300.
- **Bad lines:** `Timeout: 1801` and a second `Timeout:` line were problems, and `checks` and `accept` both exited 1.

**Factory side:** I covered the record, the landing question, the outer limit on `accept` and the stacked-check train cases with 11 named tests, which all passed. I didn't run `factory.py accept` itself in the scratch repo.

**`checks.md`, read and not run:**

- *The limit is documented*: I expect it to pass. `docs/REFERENCE.md`, `templates/checks.md` and the builder's copy of the note hold the wording it looks for, and the fixed 300 seconds wording is gone.
- *The skills name a timeout*: I expect it to pass. Ship, the land skill's `resume.md`, the build skill and the factory README each hold the phrase it looks for.

`build/land-accept.md` (attempt 3, by the train, on build `1c1d9ade23c6441c`) records both checks as passed.

**The suite:** the landing's gate record (`build/land-1.gate.md`) is PASS on the same build. I didn't run the gate or the whole suite. I also didn't try the person's `sleep 310` under a 400s limit.

**Slots:** the first try at the end-to-end script exited 75 (the machine's slots stayed short for 302.3s). The retry ran, so nothing this verdict rests on is missing.

## Evidence

```
$ bash /tmp/beh529.8ibf60/e2e.sh
$ uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take tests/test_land.py::test_sdlc_is_run_under_the_time_it_is_given tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train
```
