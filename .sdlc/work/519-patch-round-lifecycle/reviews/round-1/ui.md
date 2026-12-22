VERDICT: PASS

No screenshot shows a patching card, so the visual result of this change is unverified by eye. The shots show the board with no patch round running.

- **Styling:** the changed paths include neither `board.html` nor any stylesheet. What changes on the board is which cards get a `patching` reading and what the next-step text says, so it uses markup and classes that already exist.
- **Put-back cards:** `roundRows()` and the collapsed-card pill in `scripts/board.html` key off `c.patching`, not the card's stage. A change put back at `shipped` should therefore show the same patch row, `→ now: patching · …` line and pill as one at `test`.
- **Layout:** I found no new colour, size or layout rule, and nothing that should behave differently at 390px than before.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`, light theme only. Neither shows the dark theme.
- **Gate:** `build/round-1.gate.md` records PASS from `./check.sh --round`, exit 0, with round scope. I didn't see a test count in the part of the record I read.
- **Done well:** the board takes the patch-round wording from `sdlc.patching_step()`, the same function `status` uses, so the two can't drift apart.
- **Also done well:** the existing board still reads cleanly at both widths. At 390px the column pills wrap and the cards stack without clipping or sideways scroll in the part shown.
