VERDICT: PASS

The new test covers D2 and would fail without the fix. I found no test that can't fail. I ran no tests myself and relied on the gate record and the builder's report.

## Notes
- **Gate:** `build/patch-1.gate.md` says `GATE: PASS`, with `Scope: round` and `Exit: 0`. The record shows no failure.
- **D2 coverage:** `test_an_eject_never_commits_a_renamed_path_s_deletion` runs a real `git mv bb.txt moved.txt`, stops the round, then ejects.
  - It asserts that the stacked commit still holds `bb.txt`.
  - It asserts that `HEAD:bb.txt` equals the pre-train copy.
  - It asserts the worktree status is exactly `D bb.txt` and `?? moved.txt`.
  - It asserts `edits.paths` is `["bb.txt", "moved.txt"]`.
- **Failure shown:** the builder reports that the test failed against the old code, and failed again with the fix removed from either `_stray_paths()` or `_amend_record()`. I did not rerun those breakages.
- **Fix read against the test:** `_stray_paths()` now lists the rename's old path, so the put-back leaves both paths. `_amend_record(leave=…)` lists the old path too, so its staged `R ` entry is unstaged before the amend. Both match what the test checks.
- **Stand-in signatures:** the three tests that replaced `_status_entries` were updated to accept `olds`. Without that, they would have broken.
- **No `checks.md` section:** the new test fails only for the rename case, not for a reverted file move. So it belongs in the suite.
- NIT: tests/test_train.py:7643: the copy case (`C` code) takes the same code path as a rename but has no test. A `git mv` test covers the shared branch. {tests S low}
