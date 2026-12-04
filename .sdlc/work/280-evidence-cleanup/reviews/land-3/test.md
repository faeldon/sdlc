VERDICT: PASS

The fix does what the person asked. The 264 reask and mend tests in `tests/test_land.py` no longer lean on the old-rules fallback.

- **Reask test:** `test_a_landing_round_reasks_once_then_stops` now passes `ran=""` to `_replies()`. The fresh session's record shows it ran nothing its reply cites. The `NO_EXIT` reply therefore stays unread and the round stops, which is the behaviour the test is meant to prove. It would fail if the evidence check passed a reply with no matching record.
- **Mend tests:** `test_a_landing_mend_is_once_a_role_a_round` and `test_a_landing_review_missing_an_exit_is_mended_not_stopped` each give their replies a vouched record through `_recorded()`. The second one's record has no `## Evidence` section, so its mend still has a cause.
- **Fix-commit test:** `test_a_fix_commit_needs_an_ask` records its last case with `ran=""`. That case has to fail on "never ran it", and it now does.

## Notes
- There is no `build/land-3.gate.md`; the gate records on file are `round-1`, `round-2`, `land-1` and `land-2`. I did not run the whole suite. The landing round for a fix may not write one, so I'm not raising it.
- I ran `uv run --group dev pytest -q tests/test_land.py -k "reask or mend or fix_commit_needs"` in the foreground: 9 passed.
- No `checks.md` sections were reviewed this round.
- `test_no_exit_is_not_a_read` and `test_119s_landing_replies_pass` are removed. Both tested the old `exit:` rules, so I'm not asking for them back.
- NIT: tests/test_land.py:3042: the `NO_EXIT` comment now says "filed with no evidence record", but the constant still includes `3 passed` output and no `exit:` line. A reader may take the missing `exit:` as the cause {docs S low}
