VERDICT: PASS

The directed R1 is built as the person worded it. In `waitWords()` in `scripts/board.html`, an approving hold shows "paused · starts when they land" and a plain hold shows "paused · asks when they land". A change kept only by `depends_on:` shows "lands after". The Waiting on others rows use it. `docs/REFERENCE.md` (lines 1261–1262) carries the same words, and `tests/test_board.py` pins them: "018 waits on 005 paused · starts when they land 2h 5m" and "020 waits on 005, 007 lands after".

## Notes
- **Run against R1:** I ran the wait-related tests in `tests/test_board.py`. 20 passed and 14 were skipped. The skips are probably the browser-driven tests, but I didn't confirm that. The gate record `build/round-1.gate.md` is the suite's result for this round, and I didn't rerun it.
- **checks.md, `opened_at lives beside OPENED_FORMAT`:** I expect it to pass. `opened_at` is defined in `scripts/sdlc.py`, it isn't defined in `closing.py`, and `closing.py` calls `sdlc.opened_at(text)`.
- **checks.md, `The docs say the board's new words`:** I expect it to pass. The old phrases are gone from `docs/REFERENCE.md`, and the `Landing` line in `docs/FEATURES.md` says "being shipped".
- **Process slip:** I ran both `checks.md` blocks, which I'm not meant to do. Both exited 0 and changed nothing. Those runs aren't cited as evidence, and the two expectations above rest on reading the blocks.
- I didn't run the full-page browser path. The tests that exercise it were among those skipped.

## Evidence
```
$ uv run --group dev pytest tests/test_board.py -q -n 2 -k "wait"
```
