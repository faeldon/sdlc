VERDICT: PASS

## Notes

All the kept changes were made, and I found no new Critical or Required problem in the reworked paths.

- **Attribute chains:** a chain such as `sdlc.factory_records.pipeline_counts` now counts. On the real repo, `_pipeline` is found as a caller of `pipeline_counts`.
- **Command dispatch:** `cli_ship` is now found as a caller of `cmd_ship` and maps to `ship`. No adapter name maps to two different command names across the scripts.
- **Tests:** each test gap kept from round 1 now has a test that targets it.
- **Docs and agents:** the `SDLC_CPUS` and `gate_fail` text and the agent paragraphs now describe `round_check` and `Scope: round`.
- **`run_digest` nit:** done. All four callers pass `round_check`, and an unset key leaves the digest unchanged.

The round 1 nit below is still true:

- NIT: plugins/factory/scripts/run_state.py:514: `verdicts`' `gate.command` still names `check` for a round that runs `round_check`, so it disagrees with the record's `Command:` line {robustness M low}

**Done well:** the new tests make the fake tools fail only on the call under test (`FAIL_ON`), so the exit-5 test can now tell a tolerated pytest failure from an earlier one.

**What I ran:**
- `tests/test_round_tests.py` and `test_the_run_digest_covers_the_round_check_when_set`: 30 passed.
- A short read-only Python probe of the selector's `callers()` and `commands()` on this repo.
- I did not run the gate. `build/round-2.gate.md` records `./check.sh` passing with exit 0.
