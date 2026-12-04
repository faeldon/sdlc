VERDICT: PASS

The change uses the board's existing tokens, and both screenshots hold at their width. Neither screenshot shows an autopilot run, so the new band is judged from the CSS only.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the board, the cards' new progress rows and the `needs you` lines. At 390px, text wraps and nothing overflows or scrolls sideways. At 1280px the six columns stay readable.
- **Autopilot band not visible:** the fixture board has no autopilot run, so the band and the 3px `--stop` border around the page never appear. I checked them in `scripts/board.html:78-87` instead. They use `--stop`, `--line`, `--panel`, `--muted` and `--accent`, and the band wraps with `flex-wrap`. I have no sign of a problem, but nothing here confirms it.
- **Colour and contrast:** the border and the bold "autopilot running unattended" text are both `--stop` red. The "running unattended" wording carries the meaning, so nothing depends on colour alone.
- **Kept change (`change_risk()` shape guards):** this is backend code with no visual effect. The `problem` text it returns goes through `autopilotBand()`, which shows `autopilot: <problem>` in the quiet style. I did not review the Python itself.
- **Done well:** the band is built from `st.autopilot` alone with `textContent`-style nodes. It also has a quiet variant for an unreadable state, so a bad state file shows a muted line rather than a broken page.
