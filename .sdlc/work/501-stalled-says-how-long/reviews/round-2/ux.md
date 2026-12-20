VERDICT: PASS

The rework fixes the kept change. `skills/status/SKILL.md:60` now tells the model to quote `stalled at <step> for <n> minutes: …`, which matches the new wording in the printer and the board.

## Notes
- I read the 1280x800 screenshot and `skills/status/SKILL.md`. I did not read the 390x844 screenshot, so I haven't confirmed the phone-width layout. I also didn't open the changed code paths this round, and I didn't read `intent.md`, `spec.md` or the gate record.
- On the board, card 017 reads "Stalled at gate for 32 days". It sits in its own "Stalled 1" group under Needs you, in amber, and it shows how long the change has been stalled.
- No other copy of the old "since HH:MM UTC" Stalled wording is left. A search found `since HH:MM` only in other messages: the deploy-running line, which this change doesn't touch, and the "mending the <role> since HH:MM" stop line. That stop line is a separate message and was already worded that way.
- Nothing in the card says what to do next. The status line carries the `/sdlc-factory:build NNN` command, but the board card doesn't. That may be by design, so I'm not requiring a change.
- The "Stalled" header pill and the group heading use the same word, so the label is consistent.
