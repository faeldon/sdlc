VERDICT: PASS

## Notes

The check in `checks.md`, `## Autopilot's checks are said to run after --begin`, is read, not run. I expect it to pass.
- The diff removes `autopilot's, before its train` from `docs/REFERENCE.md` and `and autopilot before its` from `factory.py`.
- `REFERENCE.md` now reads `autopilot's, after its train begins`.
- The factory README now reads `is checks still due before the commit`. It wraps across lines, and the check collapses whitespace first, so it matches.

I didn't run the gate. Its record, `build/round-1.gate.md`, is `GATE: PASS` for this round's tree.

## Evidence

The spec names no command a person would run, since a real autopilot run is paid. So I ran the closest path, the change's own tests, with one worker. They are in `tests/test_autopilot.py` and `tests/test_train.py`, picked by the spec's Verification `-k` filter plus the R7 and R9 tests.
- Result: 42 passed, none failed, in 98 seconds.
- They cover the new order: no `accept` before `train --begin`, then one `accept` per change in `--begin`'s `accept` list.
- They cover the far-behind pass, which lands with no eject and no stop.
- They cover a failed or timed-out change, which is ejected, held in today's words and kept out of `train --stop`.
- They cover `train --eject` taking checks still due as its fault (`refusal`).
- They cover the `moved_undo` helper, a train where every change is ejected, a refused eject, the 529 R13 time-out hold and the current-`PASS` skip.
- They cover the R11 refusal wording.

I also read the diff of the docs and the `factory.py` docstring. They say the new order, and the README names the eject's new fault.
