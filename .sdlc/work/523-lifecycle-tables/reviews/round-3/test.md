VERDICT: PASS

## Notes

**Kept change.** The `fresh` sentence at `plugins/factory/README.md:796-798` is fixed. It now says `start --for build`, `patch` and `restart` refuse, naming the train, and that `fresh` leaves its branch where it is, `held` or refused. That matches `cmd_fresh()`: all three `held` returns come before `train_refusal()`, and nothing on either path moves the branch. The wording differs from the reviewer's proposed line because it also covers the upgraded-run and `stage: build` cases.

**Rework.** The `cmd_fresh()` and test docstring edits match what the code and the test do. The rework brought in no new behaviour, so it needs no new test.

**Nit still true:**
- NIT: tests/test_lifecycles.py:13: if `tables()` found nothing, the two parametrized table tests would be skipped rather than fail; assert that `TABLES` holds the five names {tests S low}

**`checks.md`, *the docs name each table*** (not run). I expect it to pass on this build and to fail without the change. It only reads files, and the reworked README sentence removes none of the names it greps for.

**Test run.** `build/round-3.gate.md` records `GATE: PASS` for `./check.sh --round` (scope: round, exit 0, 412.2 s, tree unchanged). The output it keeps is plugin validation only, so it gives no test count.

I ran these named tests, and all 7 passed in 10.92 s:

```
uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train_lifecycle.py::test_fresh_never_moves_the_branch_of_a_change_live_in_a_train tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train
```
