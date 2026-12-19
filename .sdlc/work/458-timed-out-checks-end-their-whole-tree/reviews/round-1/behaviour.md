VERDICT: PASS

I found no failures. The timeout path works end to end. A timed-out command raises `TimeoutExpired`, and no process from its tree is left running. That matches the intent's Outcome and the tail-recording and Ctrl-C items under Constraints. I didn't run the factory's `_run_check()` or `_run_setup()` directly. The new tests cover them.

## Notes
- **`checks.md`:** the change has none, so there is nothing to read or run.
- **Gate:** I read `build/round-1.gate.md`. It is green (exit 0, scope round) and I didn't rerun it.
- **Tests I ran:**
  - 11 of the change's new tests pass.
  - They cover the tree kill for acceptance checks, the factory check, setup and the hand gate.
  - They also cover Ctrl-C, the recorded timeout tail with the slots freed, the `monkeypatch.undo()` guard, and the pinned `_kill_group` copy.
- **Open question in the intent:** it asks whether the agent's own `command-run` wrapper needs the same group kill. The build leaves it out. That is a question for the person, not a failure.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_hand_gate.py tests/test_machine.py tests/test_suite_shape.py tests/test_windows.py -k "ends_its_whole_tree or ctrl_c or records_its_tail or own_undo or group_kill or measuring_never"
$ uv run --group dev python /tmp/e2e458.py
```
