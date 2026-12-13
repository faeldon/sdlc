VERDICT: CHANGES

- CHANGE: tests/test_machine.py:1366: `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but it first asserts a use row was written using the real `resource` module. Windows has no `resource`, so CI's Windows job fails here, and R5 says the test passes the same way there. With `sys.modules['resource'] = None` set before pytest starts, it fails with `AssertionError: with the accounting, a row`. Put a stand-in `resource` in place for that first half (`_fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(2.0, 2)])`), or drop the half and keep only the no-accounting assertions.
- CHANGE: tests/test_machine.py:1405: R6's "slots unchanged" assertion can't fail. The check before it takes 4 of the pool's 6 slots and the probe is a `ui-agent`, which needs only 2, so it gets them even if all 4 leaked. Assert that every slot is free instead, for example `with ExitStack() as stack: _hold_all(stack, root, 6)`, after the gate half as well as after the raising-reader half.
- CHANGE: tests/test_machine.py:1328: R3 says the row is written on every way out of the block, but no test lets an exception leave it. The exit 1, the timeout and `cmd_check()`'s `return 1` are all handled inside the `with`, so the context manager resumes normally. Replacing `machine_slots()`'s `try/finally` around `_use_end()` with a plain call after `yield` would still pass them. Add a case that raises inside `machine_slots(..., record=folder)` under `pytest.raises` and asserts one row, for both the pooled path and the `need == 0` path.

## Notes

- NIT: tests/test_machine.py:1274: the nested-check test asserts `weight` 3 and `nested` 1 but not `share`. Computing `share` from `need` instead of the full weight would pass every test; set `usable_cores` to 18 and assert `row["share"] == 12` {tests S med}
- NIT: tests/test_machine.py:1255: no use-row case runs a `ui-agent` hold, so its mapping to `kind` `agent` with weight 2 is unproven {tests S low}

**Requirement coverage**
- R1, R2, R4, R7 to R14 each have a test that would fail without the code.
- R3, R5 and R6 have tests, with the gaps above.
- D1 is covered by `test_a_use_row_never_makes_a_runs_folder`.
- R14's doc test only checks that the names appear. The spec asks for it by name, so I haven't asked for it to move to `checks.md`.
- There is no `checks.md` in the change folder.

**The gate's record** (`build/round-1.gate.md`): `GATE: PASS`, `./round-check.sh`, `Scope: round`, exit 0, 711.9 s, tree unchanged. The 80 lines it keeps are plugin validation output, so it shows no pytest count.

**What I ran**
- `uv run --group dev pytest -q -n 2 tests/test_machine.py -k "use_row or usage or measur or failed_or_timed or wait_that_runs or accounting or runs_folder or check_inside or landing_build or resolve_records"`: 19 passed.
- `uv run --group dev pytest -q -n 2 tests/test_metrics.py -k "use_ or docs_name_the_use"`: 7 passed.
- `uv run --group dev pytest -q -n 2 tests/test_retro.py -k "pipeline_use or use_quotients"`: 2 passed.
- `uv run --group dev python -c "import sys; sys.modules['resource']=None; import pytest; sys.exit(pytest.main(['-q','-p','no:cacheprovider','tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs']))"`: 1 failed, which is the Windows case above.
