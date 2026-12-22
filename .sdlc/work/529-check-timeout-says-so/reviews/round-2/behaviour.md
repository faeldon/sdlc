VERDICT: PASS

## Notes

**Kept change:** the rework made it. *The skills name a timeout* in `checks.md` now joins each file's lines and squeezes its spaces before it looks for `timed out and at what limit` and `Timed out: <name>`.

**End-to-end path:** I reran my round 1 scratch-repo script against this worktree's `sdlc.py`, with `timeout = 2` committed on the base branch. It matched the spec:

- **Limits:** `checks` gave `2, timeout_set: false` for the default and `10, true` for a check with its own line.
- **Mixed run:** `sleep 4` was `timed_out: true`, `exit: null`, `passed: false`. `sleep 3` passed under its raised limit. A check that printed `timed out after 2s` and exited 1 was `timed_out: false`, and so was the run.
- **Only a timeout:** the run's `timed_out` was true.
- **Uncommitted config:** raising the limit without committing it had no effect.
- **Bad value:** `timeout = 0` warned with the range, and the limit stayed 300.
- **Bad lines:** `Timeout: 1801` and a second `Timeout:` line were problems, and `checks` and `accept` both exited 1.

**Named tests:** 13 passed. They cover the reworked `tests/test_land.py` (the timeout record, the unchanged record, the landing question, the outer limit and R11's exact failure sentence) and the two stacked-check tests in `tests/test_train.py`.

**`checks.md`, read and not run:**

- *The limit is documented*: I expect it to pass. The reference has the `timeout = 300 … 1 to 1800` line, `timeout_set` and `Timeout: 600`, and the "within 300 seconds" wording is gone. `templates/checks.md` and the builder's copy of its note both hold `Timeout: 600`.
- *The skills name a timeout*: I expect it to pass. Ship's `SKILL.md` has `timed_out` and `timeout_set`, the land skill's `resume.md` has `timed_out`, the build skill has `timed_out` and the phrase it looks for, and the factory README has `Timed out: <name>`.

**The suite:** the gate record (`build/round-2.gate.md`, round scope) is PASS. I didn't run the gate or the whole suite. I also didn't try the person's `sleep 310` under a 400s limit.

## Evidence

```
$ uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take tests/test_land.py::test_sdlc_is_run_under_the_time_it_is_given tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train
$ bash /tmp/beh529.8ibf60/e2e.sh
```
