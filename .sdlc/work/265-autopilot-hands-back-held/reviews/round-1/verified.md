- KEPT: security: C1: plugins/factory/scripts/autopilot.py:819: A held change is handed back at `stage: test`, but `land_signals()` has no signal for an autopilot hold. A change held on a `[autopilot] guards` path, on the plugin's own code, or on a `- CONTRACT:`/`- RELAX:` line can read `clear`, and `land.auto` can then land it with no one asked.
- KEPT: test: C2: tests/test_autopilot.py: `finish()` sends a held ESCALATE to `stage: test` too, and no test holds a change whose `decision.md` reads ESCALATE and asserts `_stage_of(folder) == "test"`. Narrowing the move to READY would still pass every test.

## Notes
I ran nothing. I read the diff, `land_signals()` in `landing.py`, and `intent.md`. For C1:
- The diff adds no `held` signal to `landing.py`. The intent's constraint says a held change is "never landed by autopilot", and an auto-approved `land` would break that in effect.
- I did not confirm that `land.auto` defaults to true or that this repo leaves it unset. I took both from the change's text. If either is wrong, the severity drops but the missing signal stays.
- I did not check the exact `landing.py:665` behaviour on a held change. The `land_signals()` body I read has no autopilot-hold check.

For C2: `intent.md` leaves the ESCALATE question open, and the builder's D1 chose to move it. A test pins that choice.
