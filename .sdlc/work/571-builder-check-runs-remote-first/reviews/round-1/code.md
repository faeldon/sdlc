VERDICT: PASS

## Notes
I read the intent, plan, decision D1, the diff and the gate record. The gate record shows a green `./check.sh --round --remote`, with `Scope: round`. I ran no tests, and I did not run any `checks.md` section.

I checked each plan slice against the code and its test:
- **Remote first, taken as the round's gate:** `_remote_check()` and its wiring in `cmd_check()`. `test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate` covers it, including the agent slot's share and the `Scope: round` and `Changed:` lines.
- **Fallback and deciding runs:** `test_a_check_whose_remote_says_75_runs_the_check_here` covers the clean 75. The `red` and `edits` cases of `test_a_check_whose_remote_decides_returns_its_exit` cover a red exit and a 75 that edited the tree.
- **Staleness:** `test_a_remote_check_is_not_taken_on_a_changed_tree_or_command` covers a changed tree, a changed `round_remote`, and a changed `check` alone, which leaves the remote pass good.

`_check_stale()` and `take_check()` handle the new scope row correctly. The new `scope` key is optional and ignored by older code, so a revert is safe. `MemoryWaitExpired` subclasses `SlotWaitExpired`, so the `except` in `_remote_check()` covers both.

- NIT: plugins/factory/scripts/factory.py:6950: `_round_command()` is called before the local path even when no remote is set. This is cheap, but the plan's "no `round_remote` runs as today" is only true if that call has no side effects. A one-line test of `check` with none set would pin it, and the existing 559 tests probably do. {tests S low}

- Done well: it reuses `_held_run()`, `REMOTE_FALLBACK_EXIT` and `changed_digest()` instead of adding a second remote path. It treats a 75 that edited the tree as a fail, as `gate` does. The D1 default was raised with options and reasons.
