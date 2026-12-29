VERDICT: PASS

## Notes

- Both parts of the intent are met. `cmd_status` now also prints `■ Next up` when `nxt["in_progress"]` is non-zero. An empty register still prints no section.
- The builder traced the register readers and found no path that gives `seed_command()` or `_next_themes()` an entry without an id. I checked `_next_themes()` myself. The `rows` it builds hold only entries with ids, because the ranked `nits` line is excluded by `rule != "nits"` and the nit rows carry `n["id"]`. Dropping the id-less guards there is safe.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (Scope: round). I didn't run the gate or any test myself.
- Done well: the new test pins both the shown and the not-shown case. The rewritten 675 test no longer needs a monkeypatched id-less entry, and it now covers the free cost-S `nits` line.
- NIT: tests/test_next_up.py:1325: the docstring still says the test covers "a theme only held…"; it doesn't mention the new `nits`-line assertion. {docs S low}
- The builder left the remaining dead id-less guards (`_standings()`, `next_up()`'s `waits`, `cmd_status`'s `w["id"]` fallback, `_free_and_held()`) in `notes.md` as a follow-up. That is the right scope for this change.
