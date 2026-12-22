VERDICT: PASS

## Notes

No Critical or Required findings.

**Requirements (from the intent's Outcome):**
- **The signal:** `CLOSE_KEYS` now holds `("commands", "land_deploy_handover")`, right after `land_deploy`. `close_keys_set()` and `_close_value()` handle the list value without any change. The signal is the existing `commands` kind, so autopilot holds it the same way as the other close keys. The other keys keep their order and wording, and `scripts/closing.py`, where close reads the key, is untouched.
- **Tests:** `test_a_change_that_sets_the_handover_codes_carries_a_signal` covers setting, changing, removing and leaving the key as forked. The first three cases assert the exact wording, the entry and `clear is False`, so they would fail without the key. `test_close_keys_are_config_keys` now counts eight keys.
- **Docs:** the land skill's Step 1, the factory README and `docs/REFERENCE.md` all name the key. The autopilot skill lists no close keys, so it needs no edit.

**Done well:** REFERENCE's "since a later close runs it" became "reads it", which stays true for a key that runs no command. The as-forked case also edits another key, so it shows the signal is specific to this key rather than to any config edit.

**Commands run:** I ran only read-only commands: `git status`, `git diff`, `grep`, `sed` and `cat`. I ran no tests. The round gate's record (`build/round-1.gate.md`) shows PASS for `./check.sh --round`.
