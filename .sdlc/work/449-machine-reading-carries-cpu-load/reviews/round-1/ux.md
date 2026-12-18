VERDICT: PASS

No required changes.

## Notes
- **What I read:** `intent.md`, both screenshots, and `machineLine()` in `scripts/board.html`. I also read the `■ Machine` line code in `scripts/sdlc.py` (around line 13684).
- **Screenshots:** the 1280 and 390 boards show no Machine strip, because the fixture has no running slots. So I couldn't see the new words rendered. I judged them from the source. On a phone the strip is plain text in a `span`, so it wraps and the extra words add no control or layout risk.
- **No figures:** `machineLine()` and `status` build the cpu text only when `load` and `cores` are both numbers. With no CPU reading there are no cpu words, and no zero or dash stands in. That matches the intent.
- **Wording:** the text is `cpu 11.7/10` with `, stalled` after it. It is the same in `status` and on the board, so the same thing has the same words in both places. "cores busy" now has its figure beside it.
- **Smaller points:**
  - The board strip shows `cpu …` even when memory says "no memory reading yet". That is accurate, just slightly odd to read.
  - A cpu figure can be as old as the `at` stamp beside it. The intent already lists this as an open question and keeps the stamp, so I raise nothing.
  - `status` prints the `■ Machine` line only while slots are in use, so the figure is hidden when the machine is idle. This is the existing behaviour.
- **Done well:** the change touches only `machineLine()` on the page, as the intent asked, and the node is built from text, not from HTML. It stays quiet when there is no reading.
- **Not checked:** I didn't read the gate record.
