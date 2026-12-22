VERDICT: CHANGES

- CHANGE: scripts/board.html:518: the drawer now puts two buttons, "GitHub issue #N" and "Pull request", into `<span id="d-links">`, which has no style. `replaceChildren` (line 1889) adds them with no whitespace between, so the two bordered inline-flex buttons touch and lose the drawer head's `6px 10px` gap. Add `#d-links { display: flex; flex-wrap: wrap; gap: 6px 10px; }` beside `.d-issue` (index-1280x800.png; no screenshot opens a drawer, so this comes from the code)

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Neither shows the change: the sample repo has no change waiting on a pull request, and no drawer is open. The new card line and the drawer link were judged from the code alone. Both pages hold together at both widths, with nothing overflowing or clipped in what is shown.

**Gate:** `build/round-1.gate.md` records PASS (`./check.sh --round`, round scope).

**Smaller findings:**
- `scripts/sdlc.py:4959`: the wrongly-merged message carries literal backticks around `sdlc.py close NNN --unrecorded`. The card sets it with `textContent` (`scripts/board.html:1136`), so the backticks show as characters.
- `scripts/board.html:1125-1130`: a collapsed card's pill never reflects `c.proposal`, so a folded Landing card doesn't show that it is waiting on review or blocked.
- `scripts/board.html:1136`: states that need action (conflicts, closed, wrong merge shape) use the same muted `.meta` line as "waiting on review", so they don't stand out in Landing.

**Done well:**
- The card line reuses the existing `.meta` class and the link reuses `.d-issue`, so there are no new colours or sizes and both themes follow.
- The link is rendered only for an `https://` URL.
- The page still builds every node without HTML strings.
