VERDICT: PASS

No screenshot shows the change, because neither has a deploy card or an open drawer. My judgment of how the drawer looks comes from `scripts/board.html` alone.

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the board with the drawer closed. Neither shows any overflow, clipping or sideways scroll in the visible area.

**The change, from the source:**
- `paintDeploy()` (`scripts/board.html:1941`) now writes the `said` line to `#d-yours`, the same slot in the drawer's head that a change's drawer uses.
- That slot uses the existing `.d-yours` rule (line 355): full width, 12px, `overflow-wrap: anywhere`. A long `said` line should wrap at 390px instead of widening the drawer.
- The line takes the drawer's normal text colour and theme tokens, so it should read in both light and dark. The change adds no colour, size or class.

**Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round` (`Scope: round`, exit 0). The lines it keeps don't include a test count.

**Smaller findings:** none.

**Done well:** the fix reuses the head slot the drawer already has, so a deploy drawer should follow the same layout as a change drawer. The `said` line is still added as a text node.
