VERDICT: PASS

No screenshot shows the change. It is in the gate-queue strip (`scripts/board.html`, `gateQueue()`), which stays hidden when nothing is waiting, and neither screenshot has a waiting step. My view of the strip comes from reading the code, not from seeing it rendered.

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png`.

**Smaller findings:**
- `scripts/board.html:734`: the label still reads "gate queue", but the list now holds agent and accept steps too. A reader could take every row for a gate, although each row names its kind. The spec (R15) keeps the `Gate queue` name, so I don't ask for a change.
- `scripts/board.html:735`: each row is now longer because it carries the kind and weight, and rows are separated only by the strip's 12px gap. With several waiting at 390px, wrapped rows could be hard to tell apart, though the leading numbers help. A screenshot taken with a non-empty queue would settle it.

**What it does well:**
- The new kind and weight go into the existing strip in its own `·`-separated form, with no new style, colour or one-off class. They are written out in words, so nothing depends on colour.
- The strip wraps (`flex-wrap`), and its nodes are still built with `h()`, so longer rows should reflow rather than scroll sideways.
