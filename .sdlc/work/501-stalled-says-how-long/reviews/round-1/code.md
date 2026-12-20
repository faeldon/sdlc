VERDICT: CHANGES

- CHANGE: [contract] skills/status/SKILL.md:60: The status skill still tells the model to quote the Stalled line as `stalled at <step> since HH:MM UTC: /sdlc-factory:build NNN`. This change replaced that wording in the printer, so the skill now contradicts the output. Change it to `stalled at <step> for <n> minutes: /sdlc-factory:build NNN`. The builder's own `git grep` covered only docs, README, plugins and scripts, so it missed `skills/`. The docs reviewer may also catch this.

## Notes
- NIT: scripts/sdlc.py:6923: `idle_for` has no test for a negative span (clock skew). It clamps to 0, so it says "0 minutes", which is fine. {tests S low}
- Done well: one shared formatter (`idle_for`) serves both `status` and the board. `cli_status` now reuses a single `now`, so the printed line and the stall judgement read the same clock. The tests include a boundary table (59 minutes, 60 minutes, 23 hours, 1 day), and the builder broke each pin on purpose to check it could fail.
- I read the diff and the gate record and ran nothing. The gate record is PASS.
