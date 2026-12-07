VERDICT: PASS

## Notes

I found no Critical or Required problems.

- NIT: tests/test_modules.py:695: nothing fails if `_serve` or `shots` starts passing `jobs` to `child_env()`. That would give `[ui] serve` or `shoot` an `SDLC_CPUS` against R10 and REFERENCE.md's "nothing else is given it". `test_every_host_command_gets_child_env` accepts any `child_env(...)` call, and only setup has a behaviour test. Have it also assert that the calls in `_run_setup`, `_serve` and `shots` take no argument, and those in `_run_check` and `_claude` take one {tests S med}
- NIT: tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are still missing from `SCRIPTS`. The spec asked for this name and body, and `notes.md` already records the gap. Adding the two and asserting over a glob of `plugins/factory/scripts/*.py` would make the name true {tests S low}

**For the docs reviewer or ship:** `factory_records.py`'s `read_park()` and `capped_park()` docstrings still call themselves copies of `factory.py`'s. `notes.md` already carries this as an open item.

**Done well**
- All 15 moved functions are AST-identical to their `HEAD` versions, docstrings included, once the `factory.` prefix is stripped.
- No `factory.<name>` reference in any bound module points at a name `factory.py` no longer defines, and no caller of an old path is left.
- The four host-command sites and `_claude` all take `child_env()`. `_run_check` and `_claude` keep the environment they had, apart from `_run_check` now also dropping the markers.
- `test_every_host_command_gets_child_env` also catches a new `subprocess.run` or `Popen` added without the helper.

**What I ran**
- `uv run --group dev pytest -q -n 4 tests/test_modules.py` plus the three new env tests (`child_env`, the setup marker and the check marker): 97 passed.
- An AST comparison of `parking.py` against `HEAD`'s `factory.py`, a check of the modules' `factory.<name>` references, and `git grep` for the old names.
- I did not run the gate. Its record for this round, `build/round-1.gate.md`, is PASS.
