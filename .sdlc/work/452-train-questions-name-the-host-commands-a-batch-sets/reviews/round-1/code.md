VERDICT: PASS

I found no Critical or Required findings. All 14 requirements have code. I did not run any tests myself and relied on the round 1 gate record, which shows `GATE: PASS` for `./check.sh --round`. I did not run the `checks.md` sections either.

## Notes
- **R1–R3, R6, R7:** `close_keys_set()` compares a change's `.sdlc/config.toml` against both the fork (`merge-base`) and the base's tip. A key only the base moved, and a value the base already holds, are therefore never the change's. An unparsable config becomes a `commands` signal, never an exclusion. `land_signals()` puts it right after `deploy`. `land-check` only adds the `commands` and `cleanup` keys to an entry that has them, so a batch with neither reads as it did before. The signal makes the batch not `clear`, so `land --by auto` refuses such a change.
- **R4, R5:** `SIGNAL_KINDS` has `commands` right after `deploy`, as R4 requires. `CLOSE_KEYS` is pinned to `CONFIG_KEYS` by `test_close_keys_are_config_keys`, as R5 requires.
- **R8–R10:** `base_cleanup()` returns the command only when `close_cleanup_runs` is TOML `true`, and it runs no host command. The question, the shown text and autopilot's preview each place the cleanup clause right after the deploy clause. `land_batch()` holds a change with a `commands` signal and never passes it to `train --begin`.
- **R12, R13:** The land and autopilot skills, the factory README and `docs/REFERENCE.md` carry the wording, and the *Needs you* sentence is in. Both `checks.md` sections grep for it.
- **R14:** The parametrized `test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing` covers both a missing deploy entry and a failed one.
- **What is done well:** the change reads close's host commands without touching `closing.py`. Each new signal text is built in one place and reused for the signal, the entry and the shown text.
- **Not looked at:** I did not read the test bodies. I only listed their names.
