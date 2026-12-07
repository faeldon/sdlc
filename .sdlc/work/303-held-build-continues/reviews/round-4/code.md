VERDICT: PASS

## Notes

The kept docs change is in `AGENTS.md` as worded. It now says "Eight" and "outside the eight above", and the new sentence sits before "Never a stash". That sentence matches `cmd_start()` and `spend_hold()`: the write happens only for `--for build`, with no refusals, and never under autopilot. This also resolves my round-3 docs nit.

The `SEEN:` nit handed to the builder is fixed. `cmd_hold()` now records only waits whose `hold` is false, and `cmd_hold()`'s docstring says so. I found nothing the rework broke.

Two round-3 nits are still true, since that code didn't change:

- NIT: plugins/factory/scripts/factory.py:2280: once a dropped change is also closed, its worktree is gone and `dep_states()` reads `unknown`, so `why` says "names no open or closed change" rather than "was dropped, not landed". It still stops {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5700: `HELD:` takes every `depends_on:` id, including a dropped or unknown one that `start` only warned about at the yes. `release_state()` then refuses that hold for good {robustness S low}

**Done well:** `test_seen_names_only_what_the_train_absorbs` opens the same-code change between `start` and `hold`, which is the window the nit described. It checks both the record's `SEEN: 289` and that the newcomer still blocks the release.

**Ran:** `test_seen_names_only_what_the_train_absorbs` and `test_a_mixed_wait_releases_once_the_holding_change_closes`, in the foreground; both passed. I did not run the gate. Its round-4 record is `GATE: PASS` (`./check.sh`, exit 0, tree unchanged); the tail I read shows no test count.
