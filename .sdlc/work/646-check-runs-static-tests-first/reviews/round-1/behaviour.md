VERDICT: PASS

The static step does what the intent says. I found no CHANGE.

## Notes
- `checks.md` doesn't exist for this change, so there is nothing to read or predict.
- I couldn't run the remote path (`--remote` hand-back with exit 75). The gate mirror's budget is spent, and I'm not allowed to plant a red test. I read `check.sh` instead. Under `--remote`, a red static step prints the "couldn't run … remote wasn't started" line and exits 75. It does this before `remote_gate.py run`, so no `Remote:` line is produced. The new `test_check_remote_hands_a_red_static_step_back` covers this, and the gate record for round 1 (`./check.sh --round --remote`, exit 0, Scope: round) is green.
- Both open questions were settled as recommended. The static red is handed back as exit 75. `test_a_full_run_s_shards_hold_the_whole_suite` stays out of the set. The builder reports that no code in `scripts/` reads `Fallback:` lines. I didn't check that myself.
- The builder says no test proves `conftest.py` actually calls the refusal checks. In practice the options-refusal test does cover the `--static` side. The fixture and missing-id guards are only exercised through the collect test, which is a thin spot, not a failure.

## Evidence
- `pytest -q -p no:cacheprovider --static` gave `8 passed, 724 deselected in 1.43s`. That matches the intent's eight-test set and its under-5-s limit.
- `pytest --static --round` exited 4 and printed `--static picks its own tests: never with --round, --rest or --failed`.
- `./check.sh bogus` exited 2 and printed the usage line, which now lists the same forms as before.
- `pytest -n 2 tests/test_static_gate.py` gave 7 passed, so the guard tests pass.
- I read `check.sh` in full. Ruff and the format check run first, and `--rest` and `--failed` with ids exit before the static step, so they run only what they ran before. The static step comes before both `remote_gate.py run` and the full pytest, and the local pytest and `claude plugin validate` steps follow it.
