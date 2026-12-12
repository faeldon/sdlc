- KEPT: test: C1: tests/test_archive.py: no test fails if `_lead_line()` loses the `max(first, opened)` clamp on the idle split (`scripts/closing.py:473`). Add a case opened at 10:25, after the first run at 10:00, that asserts the `idle_*` fields add up to `idle` (R1, R4).

## Notes
- I read `intent.md`, `spec.md`, `plan.md`, the diff of `scripts/closing.py` and `tests/test_archive.py`, and `lead_time()`, `idle_split()`, `lead_trailer()`, `_lead_marks()` and `_lead_line()`. I ran `git status`, `git diff` and `grep`, and no tests.
- **The gap is real:** `_idle_shipped()` always opens at 09:00, before the first run at 10:00. No other test asserts `idle_*` values from `_lead_line()` for a change opened after its first run. Without the clamp, the split would start at 10:00 while `lead_time()` starts `idle` at 10:25.
- **The suggested values check out by hand:** idle is 10:25–10:30 plus 11:05–11:10, so `idle=10`. That gives `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`.
- **For the builder:** `_idle_shipped()` hardcodes the 09:00 opening time, so the new case needs it to take that time as an argument.
- **Gate record:** `build/round-1.gate.md` ends in `GATE: PASS`. Its first attempt failed, and I didn't look into that failure.
