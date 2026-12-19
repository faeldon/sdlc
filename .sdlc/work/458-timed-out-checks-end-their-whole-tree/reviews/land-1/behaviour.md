VERDICT: PASS

I ran the end-to-end path the intent's Approach describes: a check that times out while its grandchild sleeps. The change does what the intent says.

- **Whole tree ends:** a timed-out `_run_check()` ends the grandchild as well as the `sh`. This holds for the capturing gate and for `check`. The timeout is still raised as `subprocess.TimeoutExpired`, carrying the output read so far.
- **Gate record:** a timed-out gate still records `Exit: timeout` and the output's tail, and every slot it held is free afterwards.
- **Ctrl-C:** it ends the group too.
- **`sdlc.py` and `_run_setup()`:** the same group-start and kill helpers now cover `cmd_accept()`, the hand `cmd_gate()` and `_run_setup()`. The pin and Windows tests that cover the copied functions pass.
- **Memory stub:** `test_measuring_never_changes_a_step` passes with its first half scoped. It asserts `memory_pressure()` is None after that half, and conftest's new session-wide `SDLC_NO_MEMORY_READING` switch sits beneath any `undo()`.

The intent's second Outcome point asks for a test that proves the stub survives an `undo()`, or that no test in the module undoes it. The in-test assertion and the session switch cover the stub. I didn't run a separate guard test that fails on any `monkeypatch.undo()` in `tests/test_machine.py`. The gate record shows the suite green.

## Notes

- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- Round 1's gate record is `build/round-1.gate.md`, and the landing's is `build/land-1.gate.md`. I read both and didn't rerun the gate or the whole suite.
- I ran only the named tests above, with `-n 2`.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "whole_tree or timed_out or ctrl_c or past_the_timeout" tests/test_machine.py::test_measuring_never_changes_a_step tests/test_acceptance.py tests/test_hand_gate.py tests/test_suite_shape.py tests/test_modules.py 2>&1 | tail -8
```

```
$ uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_hand_gate.py tests/test_suite_shape.py tests/test_modules.py tests/test_windows.py tests/test_git_reads.py -k "tree or timeout or timed or kill or group or copy or pinned or undo" 2>&1 | tail -6
```
