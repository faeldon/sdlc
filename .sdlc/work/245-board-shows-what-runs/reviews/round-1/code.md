VERDICT: CHANGES

- CHANGE: [correctness] scripts/factory_records.py:1318: `change_risk()` can raise on a state that `autopilot_state()` accepts, and R15 says an unreadable state must never crash. `autopilot_state()` never checks the shape of a change's `signals`, and `weights["pushed"]` and `weights["stacked"]` are read unguarded. A landed change whose `signals` entry isn't a pair, or a `risk_weights` dict with no `pushed` key, raises `ValueError` or `KeyError`. `autopilot_band()` is called straight from `state()` with no guard, so one bad state file would turn the whole `/state.json` into an error. The fix has two parts. Validate `signals` (a list of 2-item lists) and the `pushed` and `stacked` weights in `autopilot_state()` so they give the band's `problem`. Also wrap the figures in `_autopilot_running()` so any exception becomes `{"problem": …}`. Add a test case for each.

## Notes
- NIT: scripts/board.py:241: `limit = bounds.get("hours") if isinstance(…, int | float)` also accepts a bool. `True` would read as 1 hour. {robustness S low}
- Done well:
  - The reload now loads the `sdlc.py`/`board.py` pair whole and keeps the old pair on failure.
  - The ship marker is written atomically, is per-change, and goes stale by itself.
  - `answered()` keeps a ship in progress from counting as an answered escalation.
  - The lock is only tried when a state file exists.
- D1 (the line budget moving from 480 to 483) is reasonable, and I left it as it stands.
- Ran: I read `build/round-1.gate.md`, which says the gate passed, and ran no tests myself.
