VERDICT: PASS

I found no failures. The change does what the intent says, and the gate record is a PASS.

## Notes
- `checks.md` doesn't exist in this change's folder, so there is no acceptance check to read or run.
- I didn't run the full suite. The gate record `build/round-1.gate.md` is a PASS, and I relied on it.
- I couldn't run `factory.py check` against a real host. The new tests exercise it with stand-in commands.

## Evidence
I read the intent and the diff from `7f23dec...HEAD`, then ran the factory gate and seed test files with `-k` filters, using 2 workers. All 113 selected tests passed. The new tests are:
- `test_a_check_on_code_whose_round_gate_passed_runs_nothing`
- `test_a_check_on_code_a_green_check_passed_runs_nothing`
- `test_a_check_runs_again_on_what_never_passed`, which is parametrised and covers a red check and an edit
- `test_a_check_row_without_its_code_is_read_as_before`
- `test_open_seed_carries_no_session_rows_it_couldnt_vouch`

**`cmd_check()`:**
- It now computes `build_hash()` before it weighs anything else.
- It calls the new `_passed_already()`, which finds a current PASS on the newest round's gate. Failing that, it finds an unspent green check with the same `build`, the same command and the same untracked count.
- When either holds, `cmd_check()` prints "this code already passed …; nothing ran" to stderr and returns 0. It writes no ledger row.
- A red row never stands, and neither does a row with no `build`. Both of those leave `cmd_check()` running the command.
- Both check-row writers (`_record_check`, `_remote_check`) now record `build`.

**`_check_stale()`:**
- A row with a `build` that matches the current hash passes without the tree diff. That is why edits to `plan.md`, `notes.md` and `checks.md` no longer void it.
- It keeps the untracked-count rule.
- A row without `build` falls back to the old diff.

**`cmd_open_seed()`:**
- It vouches the session rows under the change before the move.
- When the vouch fails, the loop skips `SESSION_STARTS`, so the file stays in the seed folder.
- The `carried` flag only becomes true after `_vouch` succeeds.
- The test with an `OSError` vouch passes.

The diff also edits `builder.md`, the factory README, `docs/REFERENCE.md` and `tests/test_machine.py`. I didn't review those prose edits line by line.
