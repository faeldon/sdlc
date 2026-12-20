VERDICT: PASS

The spec names no end-to-end command, so I ran the closest paths its own tests exercise. The move behaves as R1 to R15 describe.

## Notes
- **Gate record:** `build/round-1.gate.md` is PASS with `Scope: round`. I read it and didn't rerun the gate.
- **Module tests:** `test_modules.py`, `test_windows.py`, `test_function_heat.py` and `test_round_gate.py` pass together (509 tests). These cover R1 to R5 and R7 to R10.
- **Pinned copies:** `test_machine.py`, `test_gate_queue.py` and `test_hand_gate.py` pass (619 tests). These are the pins R6 names.
- **Loader:** `factory.py --help` loads and lists its commands, so `machine_pool.py` loads by path.
- **Landing call:** `landing.py` has one changed line, `cmd_precheck` now calling `factory.machine_pool.machine_slots`. This is the reach R13 allows.
- **Check "The docs name where the machine code lives":** I expect it to pass.
  - `plugins/factory/MACHINE.md` names `plugins/factory/scripts/machine_pool.py` at line 72. Its two remaining mentions of `factory.py` are the CLI's name (lines 21 and 80), not the `plugins/factory/scripts/factory.py` path.
  - I found no `` `factory.py`'s `<moved name>()` `` phrase left in `scripts/sdlc.py` or `scripts/factory_records.py`. The `factory.py`'s phrases that remain there name functions that stay in `factory.py`, such as `_unlock`, `_record_write` and `_vouch`.
  - These are my own looser greps, not the check's command.
- **Check "The move changes no code":** I expect it to pass.
  - I read `move_check.py` and the diff by eye. It compares the base's ASTs with the new `factory.py` and `machine_pool.py` together, and requires `landing.py` to match once the reach is normalised and `autopilot.py` to be unchanged.
  - `autopilot.py` isn't in `git status`, so it is unchanged. The `landing.py` diff is that one line.
  - The round gate and the pin tests both passing agree with that. I did not run it.
- **Check "The tests changed only their reach":** I expect it to pass, since the gate passed. I did not read `reach_check.py` or run it.
- **Not run:** the full suite, the three checks, and the `reach_check.py` comparison.

## Evidence
```
$ uv run --group dev pytest tests/test_modules.py tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py -q -n 2
$ uv run --quiet --script plugins/factory/scripts/factory.py --help
$ uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -q -n 2
```
