VERDICT: PASS

## Notes

No screenshot shows this change. The only visible edit to the board is on the machine strip: `machineLine()` adds "by measured fit N, by fixed weight M" (`scripts/board.html:752-754`), and `cpu: "cores busy"` is added to the cause words. The strip only appears while a step holds slots or waits for one, and neither screenshot has it. This pass therefore rests on the code, not on how the new text renders.

Screenshots read: `index-1280x800.png` and `index-390x844.png`. In both, the header, columns and cards show no overflow or clipping at either width. I read the round's gate record, which says PASS for `./round-check.sh`.

What the change does well:
- The split goes into the existing strip line, so it uses the same `.queue-strip` styling and muted colour, with no new class, colour or size.
- Its wording matches the `■ Machine:` line that `sdlc.py status` prints, so the terminal and the board say the same thing.
- It is left out when no slots are in use.
- The strip uses `flex-wrap` and the text is ordinary words, so the longer line should wrap at 390px rather than scroll sideways.

Smaller finding:
- `scripts/board.html:753-754`: the line now joins `; ` for the split and ` · ` for the memory reading. It reads fine, but it is getting long, and a phone will probably wrap it to three lines.
