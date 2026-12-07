VERDICT: PASS

The kept change is done. `test_every_host_command_gets_child_env` now records how many arguments each `child_env` call has. It requires exactly one in `_run_check` and `_claude`, and none in `_run_setup`, `_serve` and `shots`. If `_serve` or `shots` passed `child_env(2)`, the test would now fail.

## Notes
- `checks.md`: I didn't read it, because the change's scope here was the rework of `tests/test_modules.py`. I ran none of its checks.
- The gate record `build/round-2.gate.md` is green (PASS, exit 0).
- The end-to-end path is the test itself. I ran the two relevant tests, `test_every_host_command_gets_child_env` and `test_one_env_builder`, and both passed.
- I read `factory.py` as well. `_run_check` and `_claude` pass `jobs`; `_run_setup` and the UI commands pass none.

## Evidence
$ uv run --group dev pytest tests/test_modules.py -q -k "child_env or one_env"
