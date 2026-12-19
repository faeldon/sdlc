VERDICT: PASS

The R32 build follows your direction, and I found no requirement without a test that would fail without it. I judged R32 closely and checked the others only by mapping each to its named test.

**R32 (your wording)**
- `waitWords()` in `scripts/board.html:1250` gives `lands after` when the card has no hold. A hold whose yes approved the run gives `paused · starts when they land`. Any other hold gives `paused · asks when they land`.
- `test_a_waiting_row_says_why_in_plain_words` runs `waitingRows()` under node over all three kinds of row. It asserts each row's exact text and fails if `held` or `depends_on` appears as a word in any of them.
- The builder's evidence shows that test failing before the page change, so it can fail. I ran it again here and it passed.
- The older strip, wait and browser tests now quote the new words. The docs (`docs/REFERENCE.md`, `plugins/factory/MACHINE.md`, `plugins/factory/README.md`) no longer use the old labels.

**Other requirements**
- The test each of R1 to R31 names exists, in `test_next_up.py`, `test_board.py`, `test_gate_queue.py`, `test_modules.py` or `test_board_browser.py`.
- A `held_since` test beside the `HELD_TEXTS` pin covers R8.
- Three checks use real shapes of the records they read. `HELD_TEXTS` has held records both with and without `APPROVES:`. The fixture change `005-draft-sharing` gained a `session-start.jsonl` row. The R19 test covers an unvouched gate.

## Notes
- The gate record `build/round-1.gate.md` reads PASS, Scope round, exit 0. Its saved output shows only plugin-validate lines and no test count.
- I ran two named tests with `SDLC_CPUS=2`. The strip test passed, and `tests/test_board_browser.py::test_the_strip_names_what_waits_on_others` was skipped because Chromium isn't installed in this session (`tests/test_board_browser.py:469`). The R32 browser check therefore wasn't run here. The node test covers the wording.
- `checks.md` has two sections, both read-only greps.
  - *opened_at lives beside OPENED_FORMAT* looks for the `sdlc.py` definition, no definition left in `closing.py`, and the `sdlc.opened_at(text)` call. I expect it to exit 0, and it fails if the function moves back.
  - *The docs say the board's new words* squeezes spaces before grepping, so a rewrap can't break it. I expect it to exit 0, and the builder's run confirms that.
- The spec numbers its last two requirements 31 and 32, with `R31` appearing twice. The duplicate is only cosmetic.
- D2 in `decisions.md` is still open. It says `status --json` has no `themes` field, so the spec's Verification line on `startable` can't be run as written.
- NIT: `.sdlc/work/455-board-reads-at-a-glance/spec.md`: Requirements has two items numbered 31, the R31 docs requirement and the added R32 line {docs S low}
