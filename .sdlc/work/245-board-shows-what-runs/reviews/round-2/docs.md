VERDICT: PASS

The docs match the diff. I checked each claim against the code and found no CHANGE.

## Notes
- I did not raise the code finding about `change_risk()` kept from last round, since it is not a docs matter.
- NIT: `AGENTS.md`:246: the `--shipping` list names `accept` but not `gate`. Line 3076 of `scripts/sdlc.py` is inside `accept`'s command, which marks the step `gate`, so the list is right and I have no edit. {docs S low}
- Done well:
  - `docs/REFERENCE.md` gives the three-hour stale window, and it matches `SHIP_STALE = 3 * 3600`.
  - It names the `/autopilot` route, and `board.py` serves it.
  - It says the board reloads `sdlc.py` along with `board.py`.
  - `AGENTS.md` adds the ship marker as the third WAIT-free write and adds the autopilot files to the list of files core reads.
  - The ship skill's `--shipping` usage matches the doc.
- Read: `AGENTS.md`, `docs/REFERENCE.md` (diff), `docs/CONTRIBUTING.md` and `README.md` (grepped for board and reload claims only), `skills/ship/SKILL.md` (grepped for `--shipping`), and `scripts/sdlc.py` and `scripts/board.py` (grepped for `SHIP_MARKER`, `SHIP_STALE` and the `/autopilot` route). I did not read the full diff of `scripts/board.py`, `scripts/factory_records.py` or the tests.
