VERDICT: PASS

The change adds no new screens. The board's existing "problems" and "fix what its problems name" routes now carry unreadable-file messages. The round's gate tick is stricter. The ship and resolve changes have no screen.

## Notes
- **What I read.** I read both screenshots, `intent.md`, and the parts of `scripts/board.py` that build a card's problems: `_entry` lines 596–686 and the next-step wording near line 1540. I did not read `run_records.py`, `sdlc.py`, the ship skill files or the tests. I read no gate record.
- **Screenshots.** At 1280 and at 390 the board renders cleanly. Cards keep their status line and the round chips. Gate shows as "gate –" on the rounds without a vouched record, which is the intended outcome. At phone width the header pills wrap, the cards stack, and the card content stays legible.
- **States I couldn't see.** I couldn't see the new "couldn't be read" card problem, because the fixture has no unreadable file. From `board.py` at line 607, the message names the file and the error (`{what} couldn't be read: {e}`). From line 1541, the card's next step becomes "fix what its problems name". Together they tell the person what failed and what to do. That meets the spec.
- **Smaller finding.** Raw OS error text is in the message (`{e}`). That is acceptable here because the file is named and the audience is the repo's own maintainer.
- **Not checked.** I did not check the `resolve --continue` refusal wording. It is CLI text and the spec says it names the file and says how to go on. A reviewer of `sdlc.py` should confirm both.
- **Done well.** One bad file no longer takes down the whole board. The failure is shown on its own card, where the person will look, and the other cards keep working.
