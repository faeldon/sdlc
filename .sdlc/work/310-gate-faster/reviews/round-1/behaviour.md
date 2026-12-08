VERDICT: PASS

## Notes

**End to end.** I drove a train of three in a scratch host with a check that fails on change two. Before every plain reading, I ran the real `factory.py train` from both the merge base and this change, restoring the state files in between.

- All 15 readings gave the same exit code and the same JSON. They covered commit, stack, gate with bisect, eject, review, close and done.
- The train ended with `001-aa` and `003-cc` landed and `002-bb` ejected for the gate.
- Git calls, counted from git's trace, fell from 870 to 478. This count covers each whole script run, so it differs from R2's in-process count of 743 to 352.
- `rev-parse --git-path` calls never rose, and fell at three readings.

The spec's Verification line for this (`GIT_TRACE=1`, counted on stderr) shows nothing as written, because the factory captures git's stderr. I sent the trace to a file instead.

The memo tests (R1 to R6) and the portable `memo` selection pass. For the whole suite I rely on `build/round-1.gate.md`, which is green.

**R8 timing.** I timed the six tests one at a time at a load average of about 90 to 130, first on this change, then on the base.

| Test | This change | Base |
|---|---|---|
| `test_unchanged_checks_run_as_stacked_without_a_stop` | 34.3 s | 83.6 s |
| `test_an_ejection_is_recorded_and_amended_in` | 24.1 s | 65.7 s |
| `test_a_train_run_killed_at_its_gate_resumes` | 23.0 s | 49.7 s |
| `test_train_run_stops_at_a_kept_change_and_resumes` | 19.2 s | 44.6 s |
| `test_train_run_ejects_a_gate_fault_and_lands_the_rest` | 13.1 s | 67.6 s |
| `test_failing_acceptance_checks_as_stacked_eject_only_that_change` | 12.8 s | 43.9 s |

All six are much faster, but four are still over 15 s at this load.

**`checks.md`, read and not run:**

- **Slow train tests:** I expect it to pass only on a quiet machine, and to fail if it runs at today's load. The quiet-machine pass is my estimate from the ratios above and the intent's 28 to 35 s baseline, not a measurement. `test_unchanged_checks_run_as_stacked_without_a_stop` has the least margin, at roughly 14 s against 15. D4 and the builder's `PERSON:` line already leave this to the maintainer, so I raise no new change or decision. Run it on a quiet machine before the landing.
- **Removed tests are accounted for:** I expect a pass. The diff removes one test and renames another, and `## Tests removed` names both.
- **Cited tests still exist:** I expect a pass. Neither of those two names is cited in the docs the check reads.
- **Drifted files reviewed:** I expect a pass. The table in `notes.md` has a row for all ten files.
- **Nothing newly skipped:** I expect a pass. The diffs I read add no skip, xfail or deselection. The new `@needs_uv` marks don't match the pattern, and `notes.md` explains them.
- **Gate time recorded:** I expect a pass. All six keyed lines are there with numbers. The seconds were taken under load, as `notes.md` says, so they don't show a before and after for M24.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e_trace.py "$PWD" 'test ! -f bb.txt' cited
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "git or memo"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -m portable -k memo
$ uptime; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=6 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop; uptime
$ cd /tmp/310-behaviour/base && git init -q && uptime && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=6 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop; uptime
