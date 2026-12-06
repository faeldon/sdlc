VERDICT: PASS

The round-2 fix is the one-line change the person asked for. `Steps.sdlc` in `tests/test_autopilot.py` now takes `*, pinned=False`, which matches `factory._sdlc(args, cwd, *, pinned=False)`. The stand-in ignores the flag, so no behaviour changes. This is what lets `test_a_held_ready_change_is_handed_back_at_stage_test` call the real `land-check`, which passes `pinned=True`.

I read the rest of the diff against the base commit and found nothing to change.
- **Autopilot:** `finish()` hands a held change back at `stage: test`, and `hand_back()` retries a refused move as the run ends. Both are tested, including the refused-first-move case.
- **Landing:** the new `held` signal in `landing.py` is read from `runs/autopilot.md` and makes the landing ask. The landing test checks that `clear` is false.
- **README:** it is updated to match both.

## Notes
- Round 2 has no `build/land-2.gate.md` yet; only `land-1.gate.md` exists. I didn't run the gate. The builder's evidence for this round is a run of `tests/test_autopilot.py` alone (105 tests, passing) plus ruff on that file. I did not rerun those.
- The `finish()` comment says a refused move is "no cause". That is correct: `hand_back()` handles it.
- Done well: the tests cover the `done` and `ESCALATE` cases and the case where the run isn't finished, and each asserts that nothing landed.
