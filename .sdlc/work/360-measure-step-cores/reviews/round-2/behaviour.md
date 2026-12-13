VERDICT: PASS

The end-to-end path does what the spec says for every step I could run without a paid call, and the rework didn't break it. I found no failure.

## Notes

- **checks.md:** the change has none, so there is no check to predict.
- **End-to-end run:** I reused round 1's script with a new scratch repo, on macOS.
  - A `check` in a change with no `runs/` wrote no row (D1's default, still open in `decisions.md`).
  - With `runs/` present, `check` and the gate with a builder report each added one row to `runs/machine-use.jsonl`. Each row used about 1 core against a share of 7.
  - The script's first `gate`, run before a builder report existed, exited 1 and added no row.
  - After `ship` and `close`, the `Close` commit carried one `Sdlc-Use` line each for `gate` and `check`, in that order.
  - `retro --metrics` gave `pipeline.use` by step, plus the per-change figures.
- **Windows stand-in:** the portable R5 test passes with `resource` blocked before pytest starts. That was the failure both reviewers reported on `tests/test_machine.py:1366`. This stands in for a real Windows run, which I couldn't do here.
- **The other reworked tests:** the slots-all-free check and the raising-step test pass on both paths.
- **Not run end to end:** `gate --land`, `gate --land --build`, `accept`, `precheck`, an `agent` session (a paid call), and a `check` that has to wait for slots. For these I rely on the change's tests and on `build/round-2.gate.md`, which is green. That record is `Scope: round`, so the whole suite runs at the landing's gate.
- **Stale wording, not a failure:** `factory.py`'s module docstring (about line 77) still says `check` "writes nothing". The rework fixed `cmd_check()`'s docstring but not this one. In a factory change, `check` appends a use row.

## Evidence

$ env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh /tmp/use360.mEtKBp/e2e.sh "$PWD" /tmp/use360r2.rAJpag
$ uv run --group dev pytest -q -n 1 tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs tests/test_machine.py::test_a_step_that_raises_is_still_measured tests/test_machine.py::test_measuring_never_changes_a_step
$ uv run --group dev python -c "import sys, pytest; sys.modules['resource'] = None; sys.exit(pytest.main(['-q', '-p', 'no:xdist', 'tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs', 'tests/test_machine.py::test_resolve_records_hold_machine_use']))"
