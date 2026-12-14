VERDICT: CHANGES

- CHANGE: tests/test_machine.py: R8's cap has no test where `_claude()` wires it. `test_a_per_command_session_raises_its_calls_timeouts` sends `timeout: 1000`, so it still passes if `command_timeout_hook()` gets `10**12`, or `BASH_DEFAULT_TIMEOUT_MS` instead of the raised `BASH_MAX_TIMEOUT_MS`. The `test_command_timeout_*` tests pass their own `cap`, so they don't see this. Set `BASH_MAX_TIMEOUT_MS` with `monkeypatch` (say `700000`, so the test doesn't depend on the runner's environment), run the session's hook with a `timeout` above the cap minus the wait (say `800000`), and assert the raised `timeout` is `700000 + COMMAND_WAIT * 1000`.

## Notes

- NIT: tests/test_hand_gate.py: the spec's Design gives two error paths that have no test: `_take_hold()` returning `(None, None)` with no lock or content left behind, and `_note_cause()` dropping a missing or unreadable ticket. Make the hold's write raise `OSError`, then assert `_hand_slot()` still yields its slot and no `sdlc-factory-gate-hold-*` stays. {tests S med}
- NIT: tests/test_hand_gate.py:1552: `test_the_hold_copies_are_the_factorys` compares the factory's gate hold with a dict written in the test, not with the one `_hand_slot()` builds. Read the hold inside `with sdlc._hand_slot(...)` and compare its keys with `theirs`. R14's test does catch a missing required field. {tests S med}
- NIT: plugins/factory/scripts/factory.py: in `_claude()`, a failed write of the hook wrapper (return 127, both wrappers removed) has no test. {tests S low}

**Requirements**
- R1–R3, R5–R7 and R9–R15 each have a test that would fail without the change, judging by reading them against the diff.
- R8's behaviour is covered. Only the cap's wiring, above, is not.
- R16 is covered by its own test together with R14's, which reads the real hold through `factory.read_hold()`.
- R9's "no path listed twice" is caught by the exact-list assertion in `test_a_settings_env_prefix_falls_back`, project case, run from the main checkout.
- R4 and R17 are left to `checks.md`.

**Well covered**
- Every settings source is parametrized, the `~/.claude` default included.
- The captured prefix scripts are run through `command-run`, with their output and cwd file asserted.
- The hand gate's hold is checked as removed after an exception.
- The `runs/` edits in `test_gate_queue.py` and `test_machine.py` follow R13 and don't weaken what those tests assert.

**`checks.md`** (read, not run)
- *The trial switch is gone*: I expect it to pass. It can fail, since the base still has these names, and it changes nothing in the tree.
- *The docs say per command by default*: I expect it to pass, going by the doc diff. It joins lines before matching, so a rewrap won't break it, and it would fail without the change. It doesn't check `docs/CONTRIBUTING.md`; the diff does update that file.
- *command-timeout has its map entry*: I expect it to pass. The entry is one bullet line in `docs/FEATURES.md`, and the check would fail without it.

**The run**
- The gate record says `GATE: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. Its last 80 lines hold only the `claude plugin validate` output, so it shows no test count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}"` on seven named tests from `tests/test_hand_gate.py` and `tests/test_machine.py`: the three R14–R16 tests, the per-command session timeout test, the captured-scripts test, the version stand-in test and the hand-built `runs/` test. Result: `9 passed in 3.41s`.
