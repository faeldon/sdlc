VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/factory.py:1276: `_base()` reads `[git] base` from the `.sdlc/config.toml` on disk in whatever checkout it's given, and `_base_factory()` reads `factory.toml` from that branch. `cmd_land` passes the change's own worktree (`_land_readiness()`, then `load_config(root)`), so a change that names its own branch as base can choose the `[land]` settings its `land --by auto` recheck reads, `probe`'s command string included. `run_probe()`'s tree now comes from the main checkout, and `land-check` run from the main checkout is unaffected. Fix: have `_base()`, or `_base_factory()`, take the base branch's name from `main_checkout(root)`. I found this by reading the code and didn't run it.

## Notes

All five kept changes and the nit were made:

- **Base branch (security and behaviour items, and the nit):** `run_probe()` now takes the base branch's name, merge base and tip from the main checkout. `test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe` covers the exploit, and by reading it, it would fail on the old code.
- **Unread signal (test item):** `test_an_unread_probe_is_a_signal_that_stops_an_auto_landing` checks the signal and its kind, `clear` being false, the `Host's probe:` line and the `--by auto` refusal.
- **Tip versus fork (test item):** `test_the_probe_runs_the_base_branchs_tip_given_the_fork` moves `main` after the fork and tells the two commits apart.
- **AGENTS.md (docs item):** the sentence now reads as asked.

**Done well:** `plan.md` records the departure from the spec's Design step 1 and why. The new tests target the failure itself, not just the fixed code path.

**What I ran:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k probe -n "${SDLC_CPUS:-2}"`, which gave 40 passed. I took the suite's result from `build/round-2.gate.md`: PASS, with `Scope: round`.
