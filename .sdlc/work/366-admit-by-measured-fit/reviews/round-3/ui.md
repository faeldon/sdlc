VERDICT: PASS

## Notes

No screenshot shows this change, so this pass rests on the code and not on how the new text renders. The only visible edits to the board are in the machine strip: `machineLine()` adds "by measured fit N, by fixed weight M" (`scripts/board.html:752-754`), and `CAUSE_WORDS` adds "cores busy" (`scripts/board.html:733`). The strip appears only while a step holds slots or waits for one, and neither screenshot has it.

Screenshots read, both from round 3: `index-1280x800.png` and `index-390x844.png`. The visible header, columns and cards show no overflow, overlap or clipping at either width.

No changes were kept for the UI review. The round 3 rework didn't touch `scripts/board.html`; the change kept for the code review is in the scheduler, not the look. The round 3 gate record says PASS for `./round-check.sh`. The tail it keeps doesn't show the test count.

What the change does well:
- The split goes into the existing `.queue-strip` line, with no new class, colour or size.
- Its wording matches what `spec.md` R13 sets for `status`'s `■ Machine:` line, so the terminal and the board say the same thing.
- It is left out when no slots are in use.

Smaller finding:
- `scripts/board.html:753-754`: the strip line joins the split with `; ` and the memory reading with ` · `. It is getting long and will probably wrap to several lines on a phone. It is ordinary wrapping text, so it shouldn't scroll sideways.
