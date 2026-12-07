The rework made the change. Gate is green.

VERDICT: PASS

## Notes
- The kept R9/R10 change is done. `test_every_host_command_gets_child_env` at tests/test_modules.py:698 now counts the arguments of each `child_env` call. It requires exactly one in `_run_check` and `_claude`, and none in `_run_setup`, `_serve` and `shots`. Passing `child_env(2)` in a UI command would now fail it. I checked this by reading the test against `factory.py` (lines 4759, 4763, 5927, 8576, 8937, 8991). I did not run it.
- One gap: `shares[f]` raises a bare KeyError, not the assertion message, if a listed function has no `child_env` call. The `given >= HOST_CHILDREN` assertion runs first and covers that case, so this is harmless.
- NIT: tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are factory modules missing from `SCRIPTS`, so the name claims more than it proves (the spec chose the name, and `notes.md` already records the omission) {tests S low}
- I didn't re-verify that nit this round.
- I ran no tests myself. The gate record `build/round-2.gate.md` shows the check passing (`✔ Validation passed`).
- There are no `checks.md` sections to review.
