VERDICT: CHANGES

- CHANGE: [correctness] tests/test_train.py:2653: `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now has two changes with the faulty one (`bb`) on top, so no change is left above it to re-stack and land. The named successor, `test_an_ejection_is_recorded_and_amended_in`, goes through `drive_train`, not `train --run`, and I found no other `train --run` test that ejects a gate fault below another change. That rule (147 R5) is no longer pinned for the loop, against R9. Keep two changes but make the first one faulty (`check="test ! -f aa.txt"`, eject `trees[0]`, assert `landed == [trees[1].name]`), and update the assertions and docstring to match.
- CHANGE: [correctness] tests/test_train.py:2535: `test_train_run_stops_at_a_kept_change_and_resumes` has the same gap. The kept change is the last one, so the resumed `train --run` never re-stacks a change past the person's `--eject`. The named successor, `test_a_kept_landing_change_ejects_only_its_change`, uses `drive_train` and has no stop, `--eject` or resume. Keep two changes but have the reviewer keep a change in the first one, and assert that the resumed run lands the second.

## Notes

- NIT: [correctness] plugins/factory/scripts/factory.py:533: `_git_class()` keeps `rev-parse :2:x` and `cat-file blob :x`, which read the index; only `show` passes a `:`-prefixed argument through. I found no such caller today, but the spec says never to memoise an index read, so apply the `:` test to `rev-parse` and `cat-file` too {robustness S med}
- NIT: [correctness] plugins/factory/scripts/factory.py:509: `_GIT_MEMO` is one process-wide global and autopilot runs steps in threads. I found no `load_config()` call in those workers, but one added later could race between the `is not None` check and the dict access. A thread-local, or a line in `git_memo()`'s docstring, would cover it {robustness S low}

**Done well**
- The memo errs towards asking git again: an argv it doesn't recognise empties it, working-tree reads are never kept, and `_sdlc()` forgets before it runs.
- `_git()` and `_git_z()` keep separate keys, so the 246 rule holds.
- `test_the_memo_changes_no_reading` compares each reading with the memo off and on through a bisect and an ejection.

**Not settled here**
- R8's 15-second line is still unproven: the builder measured 23 to 40 s on a loaded machine. D4 leaves it to the `Slow train tests` check at landing.
- D1 to D3 are open defaults, and I have no objection to them.

**What I ran**
- I read the gate record (`build/round-1.gate.md`, PASS) and did not run the gate or any test.
- I ran read-only greps over the factory scripts and tests.
- I made one in-process call to `_git_class()` to confirm the first nit.
