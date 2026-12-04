The defect is real. Nothing in the autopilot code guards `weights["pushed"]` or a malformed `signals` entry, and `state()` calls `autopilot_band()` with no guard.

- KEPT: code: C1: scripts/factory_records.py:1318: `change_risk()` raises on a malformed `signals` entry or a `risk_weights` dict with no `pushed` or `stacked` key, and `autopilot_state()` accepts both. `autopilot_band()` has no guard, so one bad state file breaks `/state.json`.

## Notes
I read `change_risk()`, `autopilot_state()`, `autopilot_band()`, `_autopilot_running()` and `state()`. I ran nothing.
