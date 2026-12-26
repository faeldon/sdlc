VERDICT: PASS

No CHANGE or DECISION to raise. A person looking at a card for a change `train --begin` left out now gets a next step that works, and the other stops read as before.

## Notes

- **What I read.** I read the 1280px screenshot, `intent.md` and `build/land-1.md`. I read the new branch in `board.py`'s `next_action` and `next_action`'s docstring. I did not open the 390px screenshot, the other changed files or the gate record. I checked neither the added tests nor the rebased `gate.yml`, `tests/remote_gate.py`, factory or docs changes.
- **What the screenshot shows.** The 1280px screenshot is the board index fixture. It has no begin-stopped card, so I judged the new wording from the code. The page builds its text nodes through `textContent`, and this change touches only the string the page receives.
- **The task and the words.** The change swaps the misleading "fix it, then land or close by hand" advice for the stop's own first problem. The way on is `/sdlc-factory:land NNN`, added unless the problem text already names it.
- **A stop with no problem recorded.** The fallback names two ways to bring the branch up to date: `/sdlc:ship NNN` from its worktree, or `sdlc.py resolve`.
- **Other stops.** Their wording is unchanged. A stop at close or before the commit still offers the hand step, `/sdlc:close` or `/sdlc:ship`.
- **Landing round.** The only conflict was prose in `docs/REFERENCE.md`. It was resolved by keeping this change's clause and the train-patches text, and a missing conflict-marker check is the one thing I'd want confirmed: the log shows it printed 0.
- **Small point (not required).** The intent's Approach words the step as "the train left it out at begin: …". The code says "the landing stopped at begin: …". Both are clear. It matters only if the board's wording should echo the need under Needs you exactly, and the intent's open question recommends that.
- **What it does well.** The card and its own need now say the same thing. It also falls back to a usable instruction when no problem was recorded, so the card is never blank or contradictory.
