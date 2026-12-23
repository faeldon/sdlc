- KEPT: docs: C1: docs/REFERENCE.md:1453-1454: the Seeds button's count is still described as leaving out only what an open change builds. A shipped change that hasn't closed now holds its seeds and nits too, so say no change holds them, whether it is open or shipped and not yet closed.

## Notes

- I read the diff, `intent.md`, `plan.md`, the gate record (`round-1.gate.md`: PASS, `./check.sh --round`), `docs/REFERENCE.md` around lines 1122 and 1453, and the `holding` code in `scripts/sdlc.py` and `scripts/board.py`. This is Tier 1, so there is no `spec.md`. I ran no tests, since reading the code settles C1.
- The claim holds: `board.py`'s `register()` now passes `a["holding"]` to `next_up()`, so `startable` leaves out what a shipped change holds. The change already adds that rule near `docs/REFERENCE.md` line 1125, so only the board paragraph is out of date.
