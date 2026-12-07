VERDICT: PASS

No screenshot shows anything this change moved, so I have no UI change to require. The rework touched only Python scripts and tests, with no stylesheet, `board.html` or `board.py`.

## Notes

- **Screenshots read:** `round-2/ui/index-1280x800.png` and `round-2/ui/index-390x844.png`. In the captured area, cards sit cleanly in their columns, long commands wrap, and nothing overlaps or scrolls sideways at either width.
- **Not shown:** card 011, whose fixture `findings.md` this change edits, is below the visible area in both shots, so I haven't seen its problem list rendered.
- **Kept changes:** neither is visual, so the screenshots can't check them. From reading the code, the rework made both:
  - `_stayed()` in `evidence.py` now gets only the session's own marked path.
  - `_placeholders()` in `factory.py` now resolves paths found in the text, through `_through_links()`.
  - I ran nothing, and I didn't check the `factory_records.py` copy or read the new tests closely.
- **Gate:** `build/round-2.gate.md` records PASS on attempt 1, with exit 0. The lines it keeps show no test count.
- **Done well:** the board keeps its hierarchy at phone width, where "Needs you" comes first and each card's next command stays readable.
