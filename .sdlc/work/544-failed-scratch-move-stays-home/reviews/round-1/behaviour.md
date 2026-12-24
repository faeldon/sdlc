VERDICT: PASS

The change does what the intent's Approach describes. I replayed 540's committed behaviour evidence record and the `## Evidence` of its review reply through `evidence_problems()`. With `_scratch()` turned off, the judge reports one problem. With the change, it reports none.

## Notes

- **Checks:** the change folder has no `checks.md` or `decisions.md`, so there was no acceptance check to read. This is Tier 1, so the end-to-end path is the Approach and Outcome.
- **Gate:** `build/round-1.gate.md` records a PASS for `./check.sh --round` (round scope). I didn't run the gate or the whole suite again.
- **Named tests:** the two new tests, the existing failed-move-away test and the renamed marks test passed (4 passed).
- **Outcome's test:** with `_scratch()` turned off, the new accept test fails at its first case, `<tmp>/tmp.a1/host`. The harness for that run and for the replay lives in my scratch directory and changes nothing in the worktree. The replay also stubs `vouched()`, because the copied record has no entry in the scratch repo's records ledger.
- **Refusals:** the new test pins both a success with no reset line under `<tmp>`, and a failed move into another worktree or the main checkout.
- **Not covered:** only the system temp folder is written as `<tmp>` (`_placeholders()` uses `tempfile.gettempdir()`). From reading the code, a scratch directory elsewhere, such as under `/private/tmp` on macOS, would still be read as leaving the session away. The intent limits the change to `<tmp>`, so this is not a change request.
- **Machine slots:** my first three shell calls exited 75 without running. Later calls ran.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
$ uv run --group dev python <tmp>/tmp.U7N2TWayK9/replay2.py "$PWD/tests"
$ uv run --group dev python <tmp>/tmp.U7N2TWayK9/without.py "$PWD/tests"
```
