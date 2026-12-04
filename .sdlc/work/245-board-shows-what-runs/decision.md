DECISION: READY

**Why:** All six round-2 reviewers returned `VERDICT: PASS`, with no CHANGE left open. The gate (`./check.sh`) is green on the build as it stands. Spec parts A to C are built and covered by named tests, and the policy edits the spec flagged (R19) are part of the build. I found nothing in the reviews to suggest the spec was wrong.

**Open items:** none.

**Decisions to confirm:**
- SETTLED: D1: the 483-line budget in `tests/test_skills.py` (line 1341) is already in place and the gate is green. The spec (R10, *Contracts touched*) puts the marker sentence in ship's `SKILL.md`, and the budget test's own note says a clause that binds every run stays there and raises the budget. This is a test limit, not a published interface, and no `closes:` line on the intent bars settling it.

**For the person at ship:**
- Start with `scripts/board.py`: `_Live` (the reload of the `sdlc.py` and `board.py` pair), `autopilot_band()` and the new `/autopilot` route.
- Then `scripts/sdlc.py`: `shipping_of()`, `needs_of()`, `column()` and `_write_ship_marker`.
- Then `skills/ship/*.md`: `--shipping` is passed on every call, and the budget moved to 483.
- You already approved the policy edits to `AGENTS.md` (`SHIP_MARKER` as a state write with no WAIT, and core's reads of autopilot's files). They are named in the approved spec's *Contracts touched* and are built as the spec describes.
- The spec's Verification lists the checks only a person can run: the live reload, a ship run by hand, an autopilot run, and the UI and UX look.

- IMPACT: minor — the board newly shows a ship run by hand, shows an autopilot run, and reloads its code when `sdlc.py` changes.

**Undone items:** `notes.md` does not exist, so no `- [ ]` items.
