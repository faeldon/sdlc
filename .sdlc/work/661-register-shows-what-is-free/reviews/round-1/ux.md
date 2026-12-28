VERDICT: CHANGES

- CHANGE: scripts/board.html:1347: the drawer now opens on Not taken. When every open seed is held, it shows "no open seeds", though open seeds exist and the other pills have counts. Say "nothing free to start" there, and point to All to see what holds them. Keep "no open seeds" for the case where the register is empty.

## Notes
- I read both screenshots, `intent.md` and `seedsView()`, `seedRow()` and `SEED_FILTERS` in `scripts/board.html`. The screenshots show only the board's front page, not the drawer. I judged the drawer states from the code. I did not open `board.py`, `sdlc.py`, the tests or the gate record, so I have not checked the Not taken count against the Seeds button's count.
- The theme's "as one change: <command>" line (line 1353) shows under every filter, Not taken included. If a theme holds a taken seed, that command may still cover it. This contradicts the intent that a taken row offers no command. Check whether `g.command` is built from the free items only. If it isn't, hide it or rebuild it from them.
- Held rows are plain text ("held by …") with no copy button. This is clear and works without a mouse.
- The filter pills are real buttons with `aria-pressed` inside a labelled group. The filter choice is held across polls.
- The change does well in making the Not taken count come from the same `taken_by` field as the button's count. It also makes the held rows say what holds them, so the person doesn't have to guess why a seed is missing.
