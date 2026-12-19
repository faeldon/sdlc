VERDICT: PASS

I read the diff for the person's direction (R1, plain words in the Waiting on others rows). I also spot-checked R1/R2, R7/R9 and the move of `opened_at`. I did not walk requirements R3–R6, R10–R22 or R25–R28 in the diff. The PASS covers only what I read.

- **Direction followed:** `waitWords()` in `scripts/board.html` returns `paused · starts when they land` for an approving hold, `paused · asks when they land` for any other hold, and `lands after` for a change kept only by `depends_on:`. `held_approves` comes from `board.py`. The tests in `tests/test_board.py` and `tests/test_board_browser.py` pin all three phrases, and `docs/REFERENCE.md` describes them.
- **R1/R2:** `next_up()` computes `startable` from the ready ideas, bugs and nits, less `taken_ids`. `register()["count"]` and `status --json` both carry it.
- **R7/R9:** `_mark_waits()` and `_waited_since()` use `SINCE:` for a hold, then `opened`, then `created` in whole days. A card with none of those gets no time.
- **R9, move of `opened_at`:** it now sits in `sdlc.py` beside `OPENED_FORMAT`, and `closing.py` calls `sdlc.opened_at`.
- **Gate:** `build/round-1.gate.md` is PASS, with scope `round`.

## Notes
- Done well: the build follows the person's wording exactly, with the page, tests and docs all agreeing on it.
- Done well: `opened_at` moved without leaving a copy behind in `closing.py`.
- I ran no tests or commands. I relied on the recorded gate and my reading of the diff.
- NIT: scripts/board.html:1263: `waited()` formats `created`-based waits with `Math.floor(c.waited / 86400)d`, so a change created today shows `0d`. Showing `<1d` or nothing would read better. {style S low}
