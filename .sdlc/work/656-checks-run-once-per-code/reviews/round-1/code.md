VERDICT: PASS

## Notes

I found nothing to change. I read the code against the intent's Outcome, one requirement at a time.

- **Check skips code that already passed.** `_passed_already()` (`factory.py`) runs before `remote_pays()` or any command. `cmd_check()` then prints the reason on stderr, exits 0 and writes no ledger row. It covers both cases the intent names.
  - **Round gate.** The newest build round's gate has a current PASS (`run_state._gate_state()`).
  - **Unspent green check.** The newest check row is an unspent PASS whose `build` equals the current `build_hash()`. Its command must match the current `check` (or `round_remote` for a round-scope row), and the untracked count must be unchanged.
- **Reruns still happen when they should.** A red row never counts, because it requires `check == "PASS"`. A row with no `build` never counts, so changes in flight behave as before. An edit, a different command or a newly staged file each make `check` run.
- **Each check row records its code.** Both the local row and `_remote_check()`'s row now carry `build`.
- **Freshness rules agree.** `_check_stale()` compares the row's `build` to `build_hash()` and keeps the untracked-count rule. A row with `build` is no longer voided by anything in the change's folder, `plan.md`, `notes.md` and `checks.md` included. A row without `build` keeps the old tree-diff rule. The builder, README and REFERENCE docs were updated.
- **`cmd_open_seed()` vouches before it moves.** If the vouch fails, or the seed's copy wasn't vouched, `runs/session-start.jsonl` stays in the seed folder. If the later move fails, the change is left with a ledger line for a file that isn't there. That is harmless.
- **Tests.** Both seed requirements have a test that can fail.
  - **Check tests.** The new tests in `tests/test_factory_gate.py` cover the gate skip, the green-check skip, four cases that must still run, and the old-row fallback.
  - **Seed test.** `test_open_seed_carries_no_session_rows_it_couldnt_vouch` (in `tests/test_factory_seed.py`) covers the failed vouch.
  - **Changed tests.** The existing tests that ran a check twice on unchanged code now edit `README.md` between the runs.
  - **Mutation checks.** The builder's report lists a mutation for each; I did not re-run them.
- **Gate record.** `build/round-1.gate.md` is a PASS from a `check` that ran `./check.sh`, with no edits since.
- **I ran no tests**, since the gate record already holds the suite result.

- NIT: plugins/factory/scripts/factory.py:7737: `_passed_already()` is called with `build=None` when `build_hash()` raises `OSError`. The gate branch still runs without it. This is harmless, because `_gate_state()` recomputes the hash itself, but a comment would say so. {robustness S low}
