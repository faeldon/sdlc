VERDICT: PASS

No doc now says something false, and nothing the diff adds is missing from the docs.

## Notes
- Everything I checked in `AGENTS.md` and `docs/REFERENCE.md` matches the code:
  - The marker name `sdlc-ship.<NNN-slug>.json` and `SHIP_STALE`, which is three hours.
  - The five commands that take `--shipping`: `base`, `resolve`, `preflight`, `accept` and `findings`.
  - The new "three writes made with no WAIT" count in `AGENTS.md`.
  - `/autopilot` as the board's third route, and the board now reloading `sdlc.py` along with `board.py`.
- Done well: the board's new behaviour is stated once, in `docs/REFERENCE.md`. `AGENTS.md` carries only the boundary rules and points to the functions.
- NIT: `AGENTS.md`:246: the `--shipping` list names `accept` but not `gate`. Line 3076 of `scripts/sdlc.py` is inside `accept`'s command, which marks the step `gate`, so the list is right and I have no edit. {docs S low}
- Docs read: `AGENTS.md`, `docs/REFERENCE.md`, `README.md` and `docs/CONTRIBUTING.md`, plus the diffs of `AGENTS.md`, `docs/REFERENCE.md` and `skills/ship/SKILL.md`. I did not read the `skills/ship/SKILL.md` text beyond the diff. I ran only greps and `git diff`.
