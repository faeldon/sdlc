VERDICT: PASS

## Notes
- `checks.md` does not exist for this change (Tier 1), so there are no acceptance checks to read.
- I did not rerun the gate. Its record, `build/round-1.gate.md`, is PASS on `./check.sh`, From: check, build `d59827c57b7bb38f`.
- I could not run `cmd_check()` as a person would, because that would run the whole suite. I used the change's own tests as the nearest end-to-end path instead.
- Seed path: `cmd_open_seed()` now vouches the session rows under the change before the `SEED_MOVES` loop. It skips moving `session-start.jsonl` when the vouch fails or the seed's copy wasn't vouched. This matches the intent's Outcome.
- One small difference from the Approach: it has no separate "remove the vouch after the loop" step, because the file is never moved when the vouch fails. I found no behavioural gap in that.

## Evidence
I read the diff of `factory.py`, the docs and the tests. Then I ran the gate and seed test files, limited to the check, seed, carry, already and stale tests, with 2 workers: 211 passed in 100s.

These Outcome items are covered by the diff and the new tests:
- **Gate already passed:** `test_a_check_on_code_whose_round_gate_passed_runs_nothing` covers a check on code whose round gate is a current PASS. `_passed_already()` returns before any command or remote decision, exits 0, says "this code already passed …; nothing ran" on stderr, and writes no row.
- **Earlier green check:** `test_a_check_on_code_a_green_check_passed_runs_nothing` covers an unspent green check of the same command on the same `build_hash()`. `_record_check()` and `_remote_check()` now record `build` on every check row.
- **Reruns:** `test_a_check_runs_again_on_what_never_passed` is parametrised over the cases that must still run the command: a red check, an edit to code, and a different command. A row with no `build` never counts as passed.
- **Freshness rule:** `_check_stale()` now compares the row's `build` to `build_hash()`. It keeps the untracked-count rule. When the row has a `build`, edits to `plan.md`, `notes.md` and `checks.md` no longer void it. Rows without `build` fall back to today's diff, covered by `test_a_check_row_without_its_code_is_read_as_before`. `builder.md`, the factory README and `REFERENCE.md` are updated.
- **Seed vouch failure:** `test_open_seed_carries_no_session_rows_it_couldnt_vouch` makes `_vouch` raise `OSError`. The file stays in the seed folder and the change starts with no rows. The existing carry test still passes.
