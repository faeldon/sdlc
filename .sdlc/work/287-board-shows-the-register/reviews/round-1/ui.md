VERDICT: PASS

No CHANGE is needed. The new styling uses the board's existing tokens, and both screenshots hold together.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. The register drawer isn't open in either, so I judged it from the CSS alone.
- **Tokens:** the new CSS (`.seeds-btn`, `.seed-row`, `.card.seed`) uses `--chip`, `--line`, `--accent`, `--ready-bg`, `--muted` and `--ink`. All six are defined for both the light and dark themes, so nothing is hard-coded and both themes are covered.
- **Header pill:** "4 open seeds" sits cleanly in the header at 1280px. At 390px it wraps onto its own line under the stats with no overflow.
- **Seed card:** the dashed border sets the "2026-11-20-1 seed" card apart from change cards without breaking the Designing column's rhythm.
- **Drawer text:** `.seeds-view` caps the line at 72ch and uses `overflow-wrap: anywhere`, so long titles shouldn't overflow at phone width.
- **Not shown:** `.card.seed` appears only at 1280px. At 390px the first columns shown are Needs you and the later ones, so the seed card isn't visible at phone width. By the CSS it should wrap like the other cards.
- **Done well:** the drawer view reuses the existing drawer and accent treatment, with `aria-haspopup="dialog"` on the button and `aria-current` on the next-up row. The next-up row is marked by a border and background, not by colour alone.
