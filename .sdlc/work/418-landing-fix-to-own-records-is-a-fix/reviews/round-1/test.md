VERDICT: PASS

No requirement lacks a test that would fail without it.

- R1, the fix to the change's own `checks.md`: `test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate` covers it.
  - The test applies a stored fix that removes one check, and the builder rewrites only `.sdlc/work/<one>/checks.md`.
  - It asserts that the train finishes with `landed == [one]` and `ejected == []`.
  - It asserts that `stopped` never appears after the `fix` step and that `gate` runs exactly once, before `checks`.
  - It asserts that the approver judges the checks once, for this change.
  - It asserts that the `Close` commit carries the shorter `checks.md`.
  - Without the fix, `_tree_changed` returns False for a records-only diff. `stacked` is then never updated, and the loop stops on "gate named twice". The gate-once and no-stop assertions would fail in that case.
  - I did not revert the change to see the test fail, because I may not edit files.
- R2, a difference elsewhere under `.sdlc/work/` still counts as no change: the first `git diff` still excludes the whole work folder, and the second one names only the change's own three files. No test pins a differing run record or another change's folder.

## Notes
- I ran `uv run --group dev pytest tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate -q` with `SDLC_CPUS=1`, and it gave 1 passed.
- The gate record `build/round-1.gate.md` reads `GATE: PASS`, with `./check.sh` exiting 0.
- There is no `checks.md` for this change.
- NIT: tests/test_train.py:3973: no test shows that a fix touching only another file under `.sdlc/work/`, such as `runs/` or a sibling change's folder, is still taken as no change. Also, only `checks.md` is exercised, not `plan.md` or `intent.md` {tests S low}
