VERDICT: PASS

The rework fixes the change kept last round. `autopilot_state()` now checks that each change's `signals` is a list of two-item lists. It also checks that `risk_weights` holds numeric `pushed` and `stacked` values, and a bad value becomes the band's `problem`. `autopilot_band()` wraps `_autopilot_running()` in a try/except, so one bad figure shows as a quiet "autopilot: …" line and `/state.json` still loads. `tests/test_board.py` has cases for signals that aren't pairs and signals that aren't a list. The page renders a band `problem` as a quiet one-line message, not a blank region.

## Notes
- **Read:** both round-2 screenshots, the `factory_records.py` risk and state code, `board.py`'s `autopilot_band()` and `_autopilot_running()`, and the band code in `board.html`.
- **Not seen:** the autopilot band's states were not in the screenshots, because the fixture has no autopilot state. I judged them from the `board.html` code. Running, ended, interrupted and problem each have their own wording, and the summary and escalations links are real anchors with text. At 390px the page shows the Needs you column first, which keeps the task reachable on a phone.
- **Not confirmed:** I did not confirm that a test covers a missing `pushed` or `stacked` weight. Only the signals cases turned up in my search of `tests/test_board.py`. The code handles that case, so this is not a CHANGE.
- **Done well:** the page builds the band from `textContent` alone. Its failure message names the exception type, and the band stays quiet and does not alarm the person. The cards say what each needs and what to run next.
