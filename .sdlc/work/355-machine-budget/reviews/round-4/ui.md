VERDICT: PASS

No screenshot shows the change. It is in the gate-queue strip (`scripts/board.html`, `gateQueue()`), which stays hidden when nothing is waiting, and neither screenshot has a waiting step. I judged the strip from the code, not from seeing it rendered. No UI change was kept from the last round, and the reworked paths (`.sdlc/deprecations.toml`, `tests/test_machine.py`) change nothing on screen.

## Notes

**Screenshots read:** `round-4/ui/index-1280x800.png` and `round-4/ui/index-390x844.png`. The board holds together in both: nothing overlaps or clips, and at 390px the header wraps and the cards fit the width.

**Smaller findings:**
- `scripts/board.html:735-736`: each queue row now also carries the kind and weight, and only the strip's 12px gap separates one row from the next. With several steps waiting at 390px, the wrapped rows could be hard to tell apart, though the leading numbers help. A screenshot with a non-empty queue would settle it.
- `scripts/board.html:88`: the CSS comment still says "The gates waiting for a slot", but the strip now lists every kind of waiting step, as the comment above `gateQueue()` says.

**What it does well:**
- The kind and weight use the strip's existing `·`-separated form, with no new style, colour or one-off class. Both are written out in words, so nothing depends on colour.
- The strip wraps (`flex-wrap`), and its nodes are still built with `h()`, so ticket text is never read as HTML.
