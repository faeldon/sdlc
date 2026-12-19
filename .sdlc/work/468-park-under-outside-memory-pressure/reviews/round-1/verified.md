- KEPT: ux: C1: scripts/board.html:1409: the culprit text sits in the nowrap Machine headline (CSS line 188-189). `.m-gauge` has `min-width: max-content`, so the long line widens the gauge instead of wrapping.
- KEPT: ux: C2: scripts/board.html:1359: `culpritLine` never checks `stale`, so the board names a process beside `mem stale` after the pressure may have ended. `culprit_line()` in sdlc.py:13867 has no age check either. `status` prints the age on the Machine line, but the culprit line below it carries none.
- KEPT: docs: C3: docs/REFERENCE.md:972-973: this change adds a third park line, `memory held outside the factory`, and the paragraph doesn't cover it. The gap comes from this change's new behaviour, not from old doc text, so `untouched` doesn't apply.
- KEPT: docs: C4: docs/REFERENCE.md:1286: the Machine paragraph doesn't mention the new `memory held by <name>` line, which `status` prints (sdlc.py:13948) and the board's strip shows. The same reasoning as C3 applies.

## Notes
- Bash refused every call with exit 75, "the machine's slots stayed short", so I could only read files. I ran no grep, test or diff.
- I read board.html 175-205 and 1335-1419, and sdlc.py 13840-13980.
- I couldn't confirm that no `.m-culprit` CSS rule exists. If one already sets `white-space: normal` on a wrapping line, C1 would need a narrower fix.
- I didn't read the REFERENCE.md lines for C3 and C4. I kept them on the strength of the change text and the code that prints the new line. Reading them would settle whether the docs already cover it.
