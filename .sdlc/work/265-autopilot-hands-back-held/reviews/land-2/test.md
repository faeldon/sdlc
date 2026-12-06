VERDICT: PASS

The landing fix is correct. `Steps.sdlc` in `tests/test_autopilot.py` now takes `*, pinned=False`, which matches `factory._sdlc`'s signature (`factory.py:7719`). `landing.py:309` (`cmd_land_check`'s preflight) passes `pinned=True`, so the stand-in now accepts the call the real `land-check` makes.

## Notes
- **Requirement coverage:**
  - The new tests cover a held READY change handed back at `stage: test`, with `ready()` and `land-check` seeing the hold.
  - They cover a held ESCALATE handed back the same way.
  - They cover a change held before its decision is in, which stays at `build`.
  - They cover the end-of-run catch-up after a refused move to `test`, including its record line.
- **Tests that can fail:** each one asserts the change's `stage` in `intent.md` and `ready()`, so it fails if the hand-back is removed. `land-check` runs for real in the first test; only the preflight stand-in is faked.
- **`checks.md`:** none exists for this change, so there is nothing to judge.
- **Tests run:** I ran `uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or stays_at_build or run_s_end"` in the foreground. It gave 4 passed, 101 deselected. The builder reports 105 passed for the whole file.
- **Gate record:** `build/land-2.gate.md` isn't in the folder; only `land-1.gate.md` is. The script owns the gate, so I'm not raising this as a finding.
- The test helper `_held_change` has an unused `code` variable from `_loop`. It is harmless.
