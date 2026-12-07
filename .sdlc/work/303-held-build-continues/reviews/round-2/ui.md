VERDICT: PASS

No screenshot shows the change, because neither width has a held card. I judged the board text from the code, and none of the kept changes alters how the page looks.

## Notes

**Screenshots read:** round 2's `index-1280x800.png` and `index-390x844.png`. The cards in view show no overlap, clipping or sideways scroll at either width. The 390px shot only reaches the third card of NEEDS YOU.

**Board display:** the rework changed no board code or styling; on the board side it only added a test. A held card's two new `next:` sentences still go through the existing `.next code` element (`scripts/board.html:618`). That element has `overflow-wrap: anywhere` (`board.html:91`), so they should wrap in a narrow column and on a phone.

**Kept changes:** none is visual. I checked them by reading the code, the skill text and the tests, and found nothing to raise again. The gate record is PASS on its second attempt. The first attempt failed on one unused test fixture.

**Done well:**
- The new wording uses the card's existing `next:` line, with no new class, colour or size.
- `status` and the board both take it from `held_step()`. A new test in `tests/test_board.py` checks both against a `runs/held.md` on disk, before and after release.

**Smaller findings:**
- The screenshot data has no held card. Adding one to the `[ui]` fixture would let a reviewer see these longer lines at both widths.
- The waiting form is a sentence shown in monospace. The earlier `waits on …` line already did this, so it matches the board as it is.
- The "with no question" wording is already open as D6, so I have not raised it again.
