VERDICT: PASS

## Notes

No screenshot shows this change. Both screenshots (`index-1280x800.png`, `index-390x844.png`) show only the top of the board. Neither shows a proposed change's line on a card or in the drawer, or the `On the remote` section. My judgement of those rests on `scripts/board.html`, not on how they render. The phone width and the dark theme of the new section are not verified visually.

- **Screenshots:** I saw no overflow, clipping or sideways scroll in the visible part of either width.
- **Kept change:** The rework made it. `docs/REFERENCE.md:391-392` now says `status` and a running board each ask at most once every five minutes, so at most twice with both in use.
- **Gate:** `build/round-2.gate.md` records `GATE: PASS` on `./check.sh --round` (scope: round).
- **Done well:** The `On the remote` section reuses the board's own pieces (`col-head`, `meta`, `copyable` and the `--panel`, `--line`, `--accent` and `--muted` tokens), so it follows both themes without new colours. It wraps long text with `overflow-wrap: anywhere`, and it is hidden when it has nothing to say.
