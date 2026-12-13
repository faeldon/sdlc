VERDICT: PASS

No screenshot shows the change. It is in the gate-queue strip (`scripts/board.html`, `gateQueue()`), which stays hidden when nothing is waiting, and neither screenshot has a waiting step. My view of the strip comes from reading the code, not from seeing it rendered. I had no kept UI changes from round 1 to check, and `board.html` isn't among the reworked paths.

## Notes

**Screenshots read:** `round-2/ui/index-1280x800.png` and `round-2/ui/index-390x844.png`. In both, the board holds together: no overlap or clipping shows, and at 390px the header wraps and the cards fit the width.

**Smaller findings:**
- `scripts/board.html:734-736`: rows are now longer because each carries the kind and weight, and only the strip's 12px gap separates them. With several waiting at 390px, wrapped rows could be hard to tell apart, though the leading numbers help. A screenshot taken with a non-empty queue would settle it.

**What it does well:**
- The new kind and weight go into the existing strip in its own `·`-separated form, with no new style, colour or one-off class. They are written out in words, so nothing depends on colour.
- The strip wraps (`flex-wrap`), its nodes are still built with `h()`, and the global `[hidden]` rule (line 216) keeps the empty strip from showing despite its `display: flex`.
