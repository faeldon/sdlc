VERDICT: PASS

## Notes

No screenshot shows this change. The only visible edit to the board is in the machine strip. `machineLine()` now adds "by measured fit N, by fixed weight M" (`scripts/board.html:752-754`), and "cores busy" is a new cause word (`scripts/board.html:733`). The strip appears only while a step holds slots or waits for one, and neither screenshot has it. This pass rests on the code, not on how the new text renders.

Screenshots read, both from round 2: `index-1280x800.png` and `index-390x844.png`. The visible header, columns and cards show no overflow or clipping at either width. The round 2 gate record says PASS for `./round-check.sh` on its second attempt. The tail it keeps for that attempt doesn't show the test count.

No changes were kept from last round, and the rework list doesn't include `scripts/board.html`.

What the change does well:
- The split goes into the existing `.queue-strip` line, with no new class, colour or size.
- Its wording matches the `■ Machine:` line that `sdlc.py status` prints (`scripts/sdlc.py:12351-12353`), so the terminal and the board say the same thing.
- It is left out when no slots are in use.

Smaller finding:
- `scripts/board.html:753-754`: the strip line now joins the split with `; ` and the memory reading with ` · `. It is getting long and will probably wrap to about three lines on a phone. The strip uses `flex-wrap` and ordinary words, so it shouldn't scroll sideways.
