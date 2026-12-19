VERDICT: PASS

## Notes

I read both round-2 screenshots, `scripts/board.html` (`culpritLine`, `machineLine` and the `.m-culprit` CSS) and `sdlc.py`'s `culprit_line()` and its use in `print_status`. I didn't read the gate record.

**Nothing in the screenshots shows the new culprit line.** The fixture's reading has no memory pressure, so the strip just reads `mem –`. I judged the culprit line from the code.

**First kept change (culprit text clipping in the `nowrap` headline): fixed.** `culpritSpan` is now rendered after the headline, gauge and bar, as its own element. `.m-culprit` sets `white-space: normal` and `overflow-wrap: anywhere`, so it wraps at 390px and at 1280px.

**Second kept change (culprit shown for a stale reading): fixed differently, and I accept it.** I had asked for the culprit to be dropped when the reading is stale.
- **Board:** the culprit stays but is styled `m-culprit stale`, muted and italic. The headline beside it already says `mem stale · <age> ago`, so it can't read as current.
- **`status`:** the culprit line sits under a Machine line that now ends in `· <age> ago`, with the age computed even when only the culprit is present. An old culprit is dated, not hidden.
- **What a person still sees:** after a long gap, the board and `status` can still name a process, but visibly as old.

**Smaller findings**
- The stale culprit text itself carries no age on the board. The age is only in the headline above it. That is fine as the two sit together.
- On the board the culprit span has no `title` hover. The memory span's hover already gives the full reading.
- `culpritLine` and `culprit_line()` use the same words and the same condition (pressure true and a named process). That keeps the board and `status` consistent.

**Done well:** the culprit gets its own wrapping line under the gauge, and its wording is the same on the board and in `status`. It still appears when no step holds a slot (the `or culprit` condition), which is exactly when the factory parks a step because of memory held outside it.
