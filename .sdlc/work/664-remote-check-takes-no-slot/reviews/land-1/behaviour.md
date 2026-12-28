VERDICT: PASS

No changes needed. The end-to-end behaviour matches the intent, and the landing's conflict resolution is sound.

## Notes
- **checks.md:** the change has none, so there is nothing to read or run.
- **Landing conflict:** `build/land-1.md` says `docs/REFERENCE.md` was the only conflict. No conflict markers remain there. The merged sentence keeps 665's wider "slot-free read" wording and adds 664's remote-check clause after it. Both are true together.
- **Gate:** I did not rerun it. `build/round-1.gate.md` records the round-1 gate as PASS (`./check.sh --round --remote`, run on the remote mirror). The record predates the rebase, so it doesn't cover the landing's merge. That merge touched prose only.

## Evidence
I read the whole diff against `dc5f2e6`, the commit the round rebased onto.

**`cmd_command_run`:** it now sizes a Bash call that isn't a slot-free read before choosing a path. It uses `command_kind()` and, for a suite, `command_kind(remote=_round_remote(root))`. A `remote` kind goes to `_run_unheld()`, the path a slot-free read takes. That means no hold, no ticket, no `MACHINE_HELD` and no history or use row. A `factory.py check` started this way therefore books its own gate slot in `cmd_check()`, only when the gate runs here. This is what the Outcome asks for. The change leaves `remote` out of `machine_pool.py`'s `measured_cores`, which still reads old `remote` rows only to keep them out of the suite's measure, so nothing is left with no reader.

**Targeted tests run:**
- `tests/test_machine.py -k "remote_command_runs_unheld or falls_back or fallback"`: 15 passed.
- `tests/test_factory_gate.py -k "75 or fallback or fell or slot"`: 32 passed.

These include the new `test_a_remote_command_runs_unheld`, which checks a `remote`-kind command leaves no hold or ticket. They also include the parametrised `test_a_checks_fallback_holds_the_gates_cores`. With no `MACHINE_HELD` set, a remote exit of 75 runs the local check inside a gate hold of weight 4 and 12 cores. With the session's slot held, the weight is 3.

**Docs:** the README, `docs/REFERENCE.md`, `machine_pool.py` and `factory.py` docstrings all describe the remote check as unheld.
