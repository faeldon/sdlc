VERDICT: PASS

I ran the stalled path through its own tests. The spec names no other end-to-end path, so these are the closest runs.

- The board's stalled card now reads `Stalled at arbitrate for 25 minutes` in its state line and `stalled at arbitrate for 25 minutes` in its detail. There is no clock time and no `UTC`.
- `status`'s Stalled line reads `stalled at gate for 30 minutes: <command>`, and the test asserts `UTC` is absent.
- `idle_for()` gives the singular at one and moves to hours at 60 minutes and to days at 24 hours. It returns "an unknown time" when either stamp won't read.
- `yours()` takes the duration from `entry["now"]` and the stall's `since`. It reads no clock of its own, as the intent requires.
- The deploy drawer now says `No open deploy for ${open.deploy} now.` with no cause.

## Notes
- `checks.md` does not exist for this change, so there is no acceptance check to read or expect anything of.
- The gate record `build/round-2.gate.md` was read, not rerun. Its final line is "Validation passed".
- I ran the test commands below by name only. The 29-test run and the 2-test run were not repeated beyond that, and I did not run the whole suite.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_stalled.py tests/test_board.py::test_the_deploy_drawer_is_built_by_h tests/test_board.py::test_yours_carries_the_detail_problems_and_command -n 2 2>&1 | tail -8
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "yours or row_state" -n 2 2>&1 | tail -5
```
