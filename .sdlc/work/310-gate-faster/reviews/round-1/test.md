VERDICT: CHANGES

- CHANGE: tests/test_train.py: nothing fails if the memo keeps a working-tree or index read, which the spec's Boundaries forbid ("Never: memoise a working-tree or index read"); add a `portable` test that, inside one `factory.git_memo()`, reads `status --porcelain`, `ls-files`, a one-revision `diff --name-only HEAD` and `show :<path>`, changes the file or index with the test's own `_git` (not `factory._git`, which would empty the memo), reads each again and asserts the new answer

## Notes

- NIT: plugins/factory/scripts/factory.py:8238: no test fails if `_sdlc()` stops calling `_git_forget()`; inside an open memo, read a tip, move the ref with the test's `_git`, call `factory._sdlc(["config"], root)` and assert the next read is the new tip {tests S med}
- NIT: tests/test_train.py: `test_a_driven_train_reads_git_within_its_bound` passes with a count of 0 if the driver stops reaching the wrapped `cmd_train`; also assert `spans` is non-empty and `counted > 0` {tests S low}
- NIT: tests/test_train.py: no test covers `git_memo()` being cleared when its body raises (the spec's Design names this), or `load_config()` reading the base file once a call (D2) {tests S low}
- NIT: .sdlc/work/310-gate-faster/checks.md: `Removed tests are accounted for` and `Nothing newly skipped` diff from `git merge-base main HEAD`, so a change stacked in a train would also be judged on the changes below it; diffing the change's own commit and tree would avoid that {robustness S low}

**Requirement coverage**
- R1, R3, R4, R5 and R6 each have a test that would fail without the behaviour.
- R2's test counts the real readings through the driver. 370 is within half of the recorded 743.
- R7: the three memo tests are marked `portable`, their names match `-k memo`, and their helpers use git and in-process `sdlc` only.
- R5's commit goes through `-c … commit`, so it exercises the "unrecognised argv is a write" path. That satisfies R5 as written.
- R8 to R13 are covered by `checks.md`. R14 is covered by the gate.

**Reduced and removed tests**
- The cuts to two changes keep a mid-train ejection with a third change landing in `test_a_kept_landing_change_ejects_only_its_change` and `test_an_ejection_is_recorded_and_amended_in`. Both go through the in-process driver, not `train --run`.
- The stop-row assertions all moved into `test_a_stopped_trains_rows_name_it`.
- The removed unknown-key test's rule is still pinned by `test_unknown_key_is_reported` and `test_an_unknown_key_or_wrong_type_is_a_warning`.
- The drifted-file corrections I read in the diff tighten or re-describe assertions; none weakens one.

**Checks in `checks.md` (read, not run)**
- `Slow train tests`: it can fail. I can't tell whether it will pass. The only timings recorded for this build are 23–40 s on a loaded machine, against a 15 s line, and `test_unchanged_checks_run_as_stacked_without_a_stop` was not cut down. D4 and the builder's `PERSON:` line already carry this.
- `Removed tests are accounted for`: it can fail, and I expect it to pass, as both removed names are in `notes.md`.
- `Cited tests still exist`: it can fail, and I expect it to pass.
- `Drifted files reviewed`: it can fail, and I expect it to pass, as all ten rows are there.
- `Nothing newly skipped`: it can fail, and I expect it to pass.
- `Gate time recorded`: it can fail, and I expect it to pass, as all six lines are there.

**The run:** `build/round-1.gate.md` records `Verdict: PASS`, `Exit: 0`, 450.6 s for `./check.sh`. Its last 80 lines show no pytest count; the builder's report says 5,084 passed. I ran no tests myself.
