VERDICT: PASS

- FINDING: The hover that names the unbuilt answers (`title` on the flag row in `scripts/board.html:973`) works only with a mouse. Touch and keyboard users get the "Answers not built · build it first" line and the `next:` line. They don't see which D-ids are unbuilt. This doesn't block the change, because the `next:` text still gives the action.

## Notes
- I read both screenshots (1280 and 390 wide), `intent.md`, and the board changes in `board.py` and `board.html` (the unbuilt row, its hover and the `next_action` branch).
- None of the visible cards shows the new "Answers not built" row. The fixture has no unbuilt change, so I judged that row from the code. It uses the existing `flag` style, `textContent` and the same Needs you column logic as the other flags. When an answer isn't built, the card's `next:` line gives the command to run: `/sdlc-factory:build N builds them, then /sdlc-factory:land`.
- The other states I could see are intact. Card flags, the "needs you" chips, the problems disclosure and the Stalled card all render at both widths. At 390 the layout stacks into one column and stays usable.
- I couldn't see loading or error states. The change doesn't alter them.
- I didn't run the gate and didn't read `build/land-2.gate.md`. It isn't in the files I looked at, and the review rests on the code and screenshots.
- What the change does well: the card says what is wrong ("build it first") and the `next:` line gives the exact command. Both use the same words as the rest of the board.
