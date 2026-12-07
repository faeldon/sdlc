The kept change was made. The test_windows nit is still true.

VERDICT: PASS

## Notes
- NIT: tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are still missing from `SCRIPTS`. The spec asked for this name and body, and `notes.md` already records the gap. Adding the two and asserting over a glob of `plugins/factory/scripts/*.py` would make the name true {tests S low}
- Done well: `test_every_host_command_gets_child_env` now records each `child_env()` call's argument count per function. It requires exactly one argument in `_run_check` and `_claude`, and none in `_run_setup`, `_serve` and `shots`. This closes the gap on R9 and R10. The failure messages name the function.
- I read the test and the matching call sites in `factory.py` and ran no commands. They line up: `_run_check` (lines 4759 and 4763) and `_claude` (line 5927) pass `jobs`, and `_run_setup` (8576), `_serve` (8937) and `shots` (8991) pass none.
- The gate record is the script's, so I did not run the suite.
