VERDICT: PASS

Both changes kept last round were made, and I found no new Critical or Required finding.

- **Landing signal.** `land_signals()` now raises a `held` signal ("autopilot held it: <why>") from each `held:` line in the change's `runs/autopilot.md`. `AUTOPILOT_HELD_RE` matches the format `note()` writes, and `hold()` writes its line through `note()`. A handed-back change therefore no longer reads `clear` for `land.auto`. `test_a_held_ready_change_is_handed_back_at_stage_test` asserts the `held` signal and `clear is False` through `cmd_land_check`. `test_every_signal_has_a_kind` covers the new kind. The README lists it among the signals.
- **ESCALATE.** `test_a_held_escalate_is_handed_back_at_stage_test` holds a change whose decision is ESCALATE and asserts `_stage_of(folder) == "test"`. Narrowing the move to READY alone would now fail it.
- **Retry and not-done case.** `hand_back()` retries a refused move at the end of the run. `test_the_run_s_end_hands_back_a_held_change_it_missed` covers the retry. A change held before its decision is in stays at `build`, and a test covers that too.

## Notes
- NIT: plugins/factory/scripts/autopilot.py:821: `finish()` discards the result of the hold's `stage test` move. `hand_back()` retries only a refused move, and only when `reading.next == done`. If the retry also fails, the run notes it, but the held reason doesn't say the change is still at `stage: build`. A cause such as "not handed back" in `why` would show this in the summary's Held section. {robustness S low}
- Done well: the hold is now visible to the landing through the change's own record. No second marker was added, and `hand_back()` writes only a retry note that the hold regex doesn't match.
- I ran 5 named tests in `tests/test_autopilot.py`, covering the hand-back, ESCALATE, not-done and retry cases and the signal-kind test, and all passed. `build/round-2.gate.md` shows the gate green (`./check.sh`, exit 0). I didn't run the whole suite.
