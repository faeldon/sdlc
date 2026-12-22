VERDICT: PASS

## Notes

No screenshot shows the change. The panel is hidden when there are no open instructions, and the fixture repo (`drafts`) has none. So neither `index-1280x800.png` nor `index-390x844.png` shows the new *Your instructions* heading above the Machine strip. I judged the rename from the source, not from how it renders.

- **Screenshots read:** both.
  - At 1280px and 390px the header, Machine strip and cards show no visible overflow or clipping.
  - The hidden panel leaves no gap or stray border.
- **What changed on the page:** the heading in `instructionsBand()` (`scripts/board.html:1557`) and the region's `aria-label` (line 512) now both read `Your instructions`, as R12 asks.
- **Fit at phone width (from the code):** the new heading is short and sits in the same `.focus-head` element, so I expect no wrapping problem at 390px.
- **Done well:**
  - The visible heading and the accessible name match.
  - The panel keeps its existing classes and theme tokens (`--accent`, `--ready-bg`, `--line`), so no new styling was added.
  - It is still built with `h()`, not from an HTML string.
- **Smaller finding:** the screenshot fixture could carry one open instruction, ideally a ranked one, so a later change to this panel can be checked visually. This isn't required of this change.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round` (`Scope: round`).
