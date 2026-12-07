VERDICT: PASS

No screenshot shows the change. Neither width has a held card, so I judged the new board text from the code.

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png`. At both widths, the cards in view show no overflow, clipping or sideways scroll. The 390px shot only reaches the top of the NEEDS YOU column.

**What the change does on screen:** the only visible difference is the text of a held card's `next:` line. It has two new forms:
- `waits on <ids> to land, then builds on its approved run`
- `/sdlc-factory:build NNN starts its approved run, with no question`

**Done well:**
- Both forms go through the existing `.next code` element (`scripts/board.html:618`), so the change adds no class, colour or size.
- That element already has `overflow-wrap: anywhere` (`board.html:91`), so the longer sentences should wrap in a narrow column and at phone width.
- `status` and the board take the wording from one function, `held_step()`, so they say the same thing.

**Smaller findings:**
- **"With no question" can be wrong** (`scripts/sdlc.py:5937-5940`). The line depends only on `held_approves` and an empty `waits_on`. `_mark_waits()` (`scripts/board.py:169`) leaves dropped changes out of what is still waited on. So a hold whose dependency was dropped would seem to read "starts its approved run, with no question", although R5 says it stops and asks. The same applies when the base branch's gate or factory config has changed since the yes. R9 sets this wording ("once none waits"), so I have not made it a required change. The code or UX review may want to weigh it.
- **Prose in monospace:** the waiting form is a sentence rather than a command, but it renders in the monospace `code` style. The earlier `waits on … then /sdlc-factory:build NNN` line already did this, so it matches the board as it is.
- **No held card in the screenshot data:** adding one to the `[ui]` fixture would let a later review see these lines at both widths.
