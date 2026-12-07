VERDICT: PASS

No screenshot shows the change. Both show the board's columns with the register drawer (the "4 open seeds" button) closed, and that drawer is the only place the new command text could appear. `scripts/board.html` was not among the reworked paths.

## Notes

- **Screenshots read:** round 2 `index-1280x800.png` and `index-390x844.png`. In the visible area at both widths nothing overlaps, clips or spills sideways, and long commands wrap inside their cards.
- **Kept changes (ux and docs):** both are in `skills/status/SKILL.md:77-82`. It now says a `held by seed <lead>'s draft` line is not a command and to recommend the lead's line instead. It also states the new group rule: two or more open entries, one an idea or a bug, less what a draft or an open change takes. These are text edits, so I checked them in the file, not in a screenshot.
- **Drawer, from the code only:** `seedRow` and the "as one change:" line in `scripts/board.html` use the existing `.next code` style, which sets `overflow-wrap: anywhere`. Longer group commands should therefore wrap at 390px. I haven't seen this rendered.
- **Done well:** the change adds no new class, colour or size, and the held and group text reuse the drawer's existing styling.
- **Gate:** `build/round-2.gate.md` records PASS for `./check.sh`. The lines it keeps don't include a test count.
