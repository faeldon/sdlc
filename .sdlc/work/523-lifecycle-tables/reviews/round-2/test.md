VERDICT: PASS

## Notes

**Kept changes.** All three are done:
- **`docs/PROCESS.md` and `docs/CONTRIBUTING.md`:** both now say which states are stored, including a train member's `landed` and `ejected`.
- **`AGENTS.md`:** it now excepts `mark-spec`, `write-spec` and `tell`.

**Nits handed to the builder.** Both test nits are done:
- `stage`'s refusal test and the guard loop now run over `STATES`, so a change with no readable `stage:` is covered.
- With the train gone and its loop's lock still held, the test now asserts that `train --begin` refuses and writes no train.

**The rework's new guard.** `cmd_fresh` now asks `train_refusal()`. `test_fresh_never_moves_the_branch_of_a_change_live_in_a_train` covers every member state. For `live` it asserts that the branch head didn't move, so it would fail without the guard.

**Nit still true** (it wasn't among those handed to the builder):
- NIT: tests/test_lifecycles.py:13: if `tables()` found nothing, the two parametrized table tests would be skipped rather than fail; assert that `TABLES` holds the five names {tests S low}

**`checks.md`, *the docs name each table*** (not run). I expect it to pass on this build and to fail without the change. It only reads files. The reworked docs still carry the heading and table names it greps for.

**Test run.** `build/round-2.gate.md` records `GATE: PASS` for `./check.sh --round` (scope: round, exit 0, 415.4 s, tree unchanged). The output it keeps is plugin validation only, so it gives no test count.

I ran these named tests, and all 23 passed in 59.11 s:

```
uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train_lifecycle.py::test_fresh_never_moves_the_branch_of_a_change_live_in_a_train tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock tests/test_stage_lifecycle.py::test_stage_makes_only_a_declared_move tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out
```

My first shell command exited 75 because the machine's slots stayed short. It succeeded on the retry.
