VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The Approach names no command a person would run, so I used the change's own tests for `check` as the closest path.
- `build/round-2.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, scope round, exit 0). I did not run the gate again.
- I read the diff for `cmd_check()`, `_remote_check()`, `_check_stale()`, `take_check()` and the ledger row. It matches the Outcome:
  - `round_remote` runs first, with one agent slot's share.
  - A clean exit 75 falls back to the local `check`.
  - The row records `scope` as `round` or `full`.
  - `take_check()` writes `Scope: round` and `Changed:` for a remote row.
  - `_check_stale()` accepts `round_remote` only for a `round` row.
- The open question is settled in the code: a fallback after exit 75 runs the full `check`, as `check` does today.

## Evidence
I ran `uv run --group dev pytest tests/test_factory_gate.py -q -n 1 -k check` and it exited 0 with 52 passed. These are the named tests the change's behaviour rests on:
- `test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate`: it covers the remote pass, one agent slot, a share of 3 CPUs, `ROUND_ENV` told, nothing run locally, and a `Scope: round` attempt taken.
- `test_a_check_whose_remote_says_75_runs_the_check_here`: it covers the 75 fallback to the full check, with a `full` row.
- `test_a_check_whose_remote_decides_returns_its_exit`: it covers a red remote and a 75 that changed the tree. Both return the remote's exit, write a FAIL row, run nothing locally and leave the gate owed.
- `test_a_remote_check_is_not_taken_on_a_changed_tree_or_command`: it covers a remote pass that isn't taken after a tree change or a different `round_remote`. A new `check` alone leaves it taken.

I also ran the existing ledger test `test_a_check_records_what_it_ran_in_the_ledger`. It now expects `scope: full`, and it passed.
