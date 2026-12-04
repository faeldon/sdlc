VERDICT: PASS

The landing reask and mend tests in `tests/test_land.py` now hold without the old-rules fallback. I ran `uv run --group dev pytest -q tests/test_land.py -k "reask or mend"`, and all 8 passed.

## Notes
- **Reask test:** `_replies()` takes a `ran` argument, so the reask stand-in session can be given a record that runs nothing its reply cites. `test_a_landing_round_reasks_once_then_stops` passes `ran=""`, so the reply stays unread after the reask, as the test intends. A comment gives the reason.
- **Mend tests:** each filed reply now gets a vouched evidence record from `_recorded()`. No reply is judged without a record, so none passes or fails for the wrong reason.
- **Retired tests:** `test_no_exit_is_not_a_read` and `test_119s_landing_replies_pass` are removed with the old no-`exit:` rules they pinned.
- **Gate record:** the `build/` folder has no `land-3.gate.md`, only `land-1` and `land-2`. That is the script's to account for. It is not a finding on this fix, so I judged the fix on the named tests alone.
- **Tests run:** only the 8 reask and mend tests above, in the foreground. I did not run the gate or the whole suite.
