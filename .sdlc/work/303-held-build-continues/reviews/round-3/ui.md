VERDICT: PASS

No screenshot shows this change, because neither width has a held card. I judged the board text from the code.

## Notes

**Screenshots read:** round 3's `index-1280x800.png` and `index-390x844.png`. The cards in view show no overlap, clipping or sideways scroll at either width. The 390px shot only reaches the third card under NEEDS YOU.

**Board display:** the rework didn't touch `scripts/board.py` or `scripts/board.html`. A held card's `next:` sentence still renders in the existing `.next code` element (`scripts/board.html:618`). That element has `overflow-wrap: anywhere` (`board.html:91`), so the longer lines should wrap in a narrow column and on a phone.

**Kept change:** it is a test change with nothing visual. `test_the_run_fields_are_the_run_start_names` in `tests/test_factory.py` now compares every `RUN_KEYS` field with `start`'s output. It also checks that `hold` accepts `start`'s digest and refuses it once `sensitive` changes. I read the test but didn't run it, and I have nothing to raise again. The gate record is PASS on its first attempt.

**Done well:**
- The approved-run wording uses the card's existing `next:` line, with no new class, colour or size.
- `status` and the board both take that wording from `held_step()`, so they can't drift apart.
- `held_approves()` returns nothing for a released hold, so such a card stops advertising an approved run.

**Smaller findings:**
- The screenshot data has no held card. Adding one to the `[ui]` fixture would let a reviewer see these lines at both widths.
