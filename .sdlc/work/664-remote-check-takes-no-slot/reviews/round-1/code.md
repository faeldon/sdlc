VERDICT: PASS

## Notes

I found nothing that needs rework. Every requirement has code, and the tests would fail without it.

- **Remote commands run unheld.** `cmd_command_run` (`factory.py` ~11177) now sends a command of kind `remote`, like a slot-free read, through `_run_unheld()`. It sizes the command once, up front. A `suite` is re-sized with `remote=_round_remote(root)`, so a `check.sh --remote` and a `factory.py check` with `round_remote` set run unheld. Without `round_remote`, `factory.py check` stays a held `suite`.
- **Test for no hold.** `test_a_remote_command_runs_unheld` (`tests/test_machine.py`) covers all three cases. For the two remote ones it asserts no hold, no ticket, no history row, no use row and no `MACHINE_HELD`. For the held `suite` case it asserts a `fit` hold and a `suite` history row.
- **Test for the local leg.** `test_a_checks_fallback_holds_the_gates_cores` now runs with `MACHINE_HELD` set and unset. With none set, the local fallback books the full gate weight of 4 inside `machine_slots()`, which is the new unheld path's case. That covers the Outcome's `cmd_check()` requirement.
- **`cmd_check()` is unchanged.** Its local leg still takes `machine_slots()` with `held_weight()`. The remote leg goes through `_held_run()`'s `machine_slots` as before. So the README's claim that `factory.py check` holds its own slot for the remote leg is true.
- **Docs.** `docs/REFERENCE.md`, the README and the docstrings (`machine_pool.py` and `command_kind()`) were updated to match.
- **Gate record.** `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round --remote`. I did not run the gate or any test myself.
- **Kept on purpose.** `measured_cores()` still takes a `remote` size, and `command_kind()` still returns `remote`. The `command_kind()` pure-function tests need the second, and `measured_cores()` stays generic over sizes, with its docstring noting the old rows. I found no booking branch left with no reader, so this is not a finding.

- NIT: docs/REFERENCE.md:664: the added lines are longer than the surrounding wrap, as are the README lines at `plugins/factory/README.md` ~590, ~3640 and ~3653 {style S low}
