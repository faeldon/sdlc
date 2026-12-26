VERDICT: PASS

I found no required changes. The change only rewords one line of text on a card. It adds no control and no state, and no screen it touches fails.

## Notes
- **What I read:** `intent.md`, both screenshots (1280 and 390 wide), and `scripts/board.py` around lines 1440–1500. I read the next-step branch for a stopped landing, and I did not open the tests or `docs/REFERENCE.md`.
- **Gate record:** I did not read `build/round-1.gate.md`. I'm judging the wording only.
- **Screenshots:** The board's index page shows no change left out at begin, so the new text isn't visible in either shot. The cards that show don't use this branch, and nothing in the layout is altered. I judged the new wording from the code. It is plain text, and the intent says the board builds nodes with `textContent`.
- **The wording:** A begin stop now reads `the landing stopped at begin: <first problem>, then /sdlc-factory:land NNN`. It no longer offers the hand close or ship, which can't work on a branch that is behind the base branch. The next step is clear, and "begin" is the same term the need uses.
- **Smaller points:**
  - When the problem already names `/sdlc-factory:land NNN`, the `, then …` tail is dropped, so the command isn't said twice.
  - With no problem recorded, the fallback says `the landing stopped at begin: the train left it out: bring it up to date with /sdlc:ship NNN from its worktree, or sdlc.py resolve, then /sdlc-factory:land NNN`. That reads slightly heavy, because "stopped at begin" and "left it out" both appear. It is still understandable.
  - The intent's Approach quotes `the train left it out at begin: …`, but the code writes `the landing stopped at begin: …`. This keeps the same "landing stopped at …" opening as every other stop. It is a small deviation from the intent, and I'd leave it.
- **Done well:**
  - It uses the stop's own recorded reason, so the card and its need under Needs you say the same thing.
  - Every other stop's wording is unchanged.
