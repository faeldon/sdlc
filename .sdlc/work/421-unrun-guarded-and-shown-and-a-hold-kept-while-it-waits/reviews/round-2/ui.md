VERDICT: PASS

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`, both round 2. Neither shows a review chip with an `UNRUN` verdict, which is this change's only visual addition on the board. That state is judged from `scripts/board.html` (line 123, lines 463–468), not from a render.
- **Rework:** it touched no `scripts/board.html` or `scripts/board.py`. The three changes kept last round are about a stop message and `AGENTS.md`, so none has anything to check in the screenshots.
- **Fits at both widths:** at 1280px the six columns and their cards align, and the round chips wrap inside their cards. At 390px the board stacks to one column with "Needs you" first, and nothing in view overflows or clips.
- **Smaller:** an `UNRUN` chip is told apart by a strike-through and muted text, so it doesn't depend on colour alone. Its full meaning is only in the `title`, which a touch user at 390px can't hover. That doesn't block this change.
- **Done well:** `.chip.UNRUN` sits beside `.chip.PASS`, `.chip.CHANGES` and `.chip.missing` and uses the existing `--muted` token, with no new colour or size.
