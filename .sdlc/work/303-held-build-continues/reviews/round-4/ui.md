VERDICT: PASS

## Notes

No screenshot shows the change. Its only visible effect on the board is the `next:` line of a held card whose yes approved the run (`held_approves`), and neither shot has a held card. I judged that part from the code, not from how it looks.

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png` from round 4. At both widths, the cards shown have no visible overflow, clipping or sideways scroll.
- **Styling:** the new wording from `held_step()` (`scripts/sdlc.py:5927`) goes through the existing `next:` line in `scripts/board.html:618`. `.next code` already sets `overflow-wrap: anywhere`, so the longer sentences should wrap inside a card at either width. The change adds no new class, colour or size.
- **Kept change from round 3:** it was made. `AGENTS.md:116` now says "Eight", the `start --for build` / `RELEASED:` sentence comes before "Never a stash", and line 260 says "the eight above".
- **Gate:** `build/round-4.gate.md` records PASS (`./check.sh`, exit 0). The lines it kept don't include a test count.
- **Done well:** `status` and the board take the held wording from the same `held_step()` function, so the two can't describe one held change differently.
