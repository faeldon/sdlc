VERDICT: PASS

The change to the board is one text fragment. `machineLine()` in `scripts/board.html` now appends ` · cpu 2.5/8` (and `, stalled` when set) to the existing machine strip's text. It uses the same `h("span")` node, so it adds no new colour, class, size or element.

- **CHANGE:** none.
- **Handling of old readings:** the fragment only shows when the reading carries numeric `load` and `cores`. An older reading without them shows the line as before.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Neither shows the machine strip, because the fixture has no live holds or waiting steps. No screenshot shows the change, so I judged it from the code at `board.html:756-767`.
- The strip's text is one `span`, so the extra fragment wraps with the rest of the line. It can't add a horizontal overflow at 390px. I couldn't check that visually.
- `CAUSE_WORDS` already had `cpu: "cores busy"`, so the new wording matches what was there.
- Done well: the change is minimal and defensive. It type-checks both fields, formats the load to one decimal, and keeps the strip's styling as it was.
