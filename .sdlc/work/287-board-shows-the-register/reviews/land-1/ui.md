VERDICT: PASS

The new styling uses the board's existing tokens (`--chip`, `--line`, `--accent`, `--ready-bg`, `--muted`). Each token is defined in both the light and dark palettes, so nothing hard-codes a colour.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Desktop:** the "4 open seeds" pill sits in the header beside the counts and doesn't crowd them. The dashed seed card in Designing reads as a draft next to the solid change cards. It carries a "seed" badge and a state line.
- **Phone:** the header wraps cleanly and the pill drops to its own line. Nothing overflows sideways.
- **Not shown:** the register drawer view (`.seeds-view`) isn't in either screenshot, so I judged it from the CSS only. It has a 72ch cap, `overflow-wrap: anywhere` and a tokenised next-up highlight.
- **Small finding:** the dashed seed card shows `T2` and the "seed" badge in the same colour. This is cosmetic only.
- **Done well:** the register reuses the board's existing chip, card and badge patterns. The seed card also drops its pointer cursor and its hover border change, which signals that it opens nothing.
