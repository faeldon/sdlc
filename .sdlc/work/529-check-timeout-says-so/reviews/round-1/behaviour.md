VERDICT: PASS

- FINDING: The first try at rerunning the end-to-end script exited 75 (the machine's slots stayed short for 302.7s). The second try ran, so nothing this verdict rests on is missing.

## Notes

**End-to-end path.** I used a scratch repo with `timeout = 2` committed on the base branch and ran this worktree's `sdlc.py`. Every result matched the spec:

- **Limits:** `checks` gave `timeout: 2, timeout_set: false` for the default and `10, true` for a check with its own `Timeout: 10`.
- **Mixed run:** `sleep 4` was `timed_out: true`, `exit: null`, `passed: false`. `sleep 3` passed under its raised limit. A check that printed `timed out after 2s` and exited 1 was `timed_out: false`. The run's `timed_out` was false.
- **Only a timeout:** the run's `timed_out` was true.
- **Uncommitted config:** raising the limit to 30 without committing it had no effect.
- **Bad value:** `timeout = 0` warned with the range and left the limit at 300.
- **Bad lines:** `Timeout: 1801` and a second `Timeout:` line were problems, and `checks` and `accept` both exited 1.

**Factory and train side** (the record, the landing question, the train's pause and both ways on, a changed limit, autopilot's hold): 13 of the change's named tests passed.

**checks.md**, read and not run:

- *The limit is documented*: I expect it to pass. The reference has the `timeout = 300 … 1 to 1800` line, `timeout_set` and `Timeout: 600`, and no longer says "within 300 seconds". The template and the builder's copy of its note both hold `Timeout: 600`.
- *The skills name a timeout*: I expect it to pass. The diff shows each phrase it looks for in ship's `SKILL.md`, the land skill's `resume.md`, the build skill and the factory README.

**The suite:** the gate record (`build/round-1.gate.md`, round scope) is PASS. I didn't run the gate or the whole suite. I also didn't try the person's `sleep 310` under a 400s limit.

## Evidence

```
$ bash /tmp/beh529.8ibf60/e2e.sh
$ uv run --group dev pytest -q -n ${SDLC_CPUS:-1} tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out tests/test_land.py::test_a_record_with_no_timeout_reads_as_it_did tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train tests/test_train.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun tests/test_train.py::test_a_changed_limit_is_a_changed_check tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
$ cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n -i "within 300\|300 seconds" -- docs skills plugins templates
```
