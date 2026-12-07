VERDICT: PASS

No screenshot shows the change. In `scripts/board.html` the change is to a comment only, per the plan and the builder's report. What can differ on screen is the command text inside the register drawer (the "4 open seeds" button), and neither screenshot opens it. So I judged that part from the code, not from how it looks.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. At both widths I saw no overlap or clipping, and long commands wrap inside their cards.
- **Held-seed line, from the code:** `held by seed <lead>'s draft` reaches the drawer as `r.command`, so it shows in monospace `<code>` like a command. If that seed ranks first, it also follows "Next, as status ranks it:". The existing `fix …'s Issue: line (#N) first` text takes the same path, so this follows the current styling and I don't ask for a change.
- **Longer group commands, from the code:** a theme's command can now carry more ids, with its bugs and nits. `.next code` and `.seeds-view` both set `overflow-wrap: anywhere`, so it should wrap at 390px rather than scroll sideways.
- **Done well:** the change adds no new class, colour or size. The new text uses the drawer's existing `.next` styling, and the drawer's "as one change:" label already fits a group that holds more than ideas.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh`. The lines it keeps don't include a test count.
