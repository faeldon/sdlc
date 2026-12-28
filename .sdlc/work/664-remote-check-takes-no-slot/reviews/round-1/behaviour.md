VERDICT: PASS

- FINDING: `machine_pool.py`'s module docstring (line 4) now lists "a remote check, 664" among the things that hold a share of the pool. That is the opposite of the change, because a remote check now runs unheld. Reword it as an exception. Nothing fails because of it.

## Notes
- There is no `checks.md` in the change folder, so there is nothing to read or predict.
- The intent is Tier 1 and has no spec. The Approach names no command, so I ran the closest path, which is the change's own tests through `command-run`.
- `command_kind()` still returns `remote`, and `cmd_command_run()` reads it to decide to run unheld. No `remote` size is booked any more, so the intent's removal item holds. `measured_cores()` keeps its `remote` rows only to exclude them from a `suite`'s measure, and its docstring says so.
- The Outcome says the `remote` size's booking path is removed. I found no leftover booking code for that size in `factory.py`.

## Evidence
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, scope round, exit 0). I did not run the gate or the whole suite again.
- I read the diff against the merge base. In `cmd_command_run`, a Bash command that isn't slot-free is now sized first. A `suite` is re-sized with `remote=_round_remote(root)`. A size of `None` or `remote` goes through `_run_unheld()`, which sets no `MACHINE_HELD`, writes no ticket and leaves no hold.
- Any other size takes the pool hold as before. `cmd_check()` is unchanged, so its local leg still takes its own gate slot through `machine_slots()`.
- I ran the named tests: `test_a_remote_command_runs_unheld` (3 cases), `test_a_checks_fallback_holds_the_gates_cores` (2 cases), `test_measured_cores_keeps_remote_apart`, `test_only_a_small_command_takes_the_wide_room` and the `command_kind` tests. All 14 passed.
- The `runs_unheld` test shows the two remote kinds (`check.sh --round --remote`, and `factory.py check` with `round_remote` set) run with no hold, no ticket, no history row, no use row and an empty `MACHINE_HELD`. A `factory.py check` without `round_remote` is still a held `suite` (`MACHINE_HELD` is 1).
- The fallback test shows `cmd_check()` runs its local command inside a gate hold of weight 4 and 12 cores when no agent slot is held, and weight 3 when one is. This covers the second Outcome bullet.
