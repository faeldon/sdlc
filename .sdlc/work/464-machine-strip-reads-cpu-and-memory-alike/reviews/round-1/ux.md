VERDICT: PASS

## Notes

I read both screenshots (1280×800 and 390×844), `intent.md`, `build/round-1.gate.md` (GATE: PASS) and the Machine strip code in `scripts/board.html`: `machineLine()`, `memoryTitle()`, and the `.m-gauge`, `.m-headline` and `.machine-bar` CSS. I did not read the Python changes or the tests.

**What I saw in the screenshots.** The fixture has no machine reading, so the strip shows `Machine … mem –` over an empty 10-cell meter. The `cpu` figure is left out, and no bar is drawn because nothing binds. The heading line stays on one line at both widths, the strip stacks cleanly at 390px, and nothing overflows or wraps. I could not see the populated, over-1×, critical or stale states. I judged them from the code.

**States, from the code:**
- **No reading:** `mem –` with the hover "no memory reading yet".
- **Over 1× or under kernel pressure:** the wait colour plus bold weight, so it isn't colour alone. Critical uses the stop colour, also bold.
- **Stale:** `cpu stale · mem stale · <age> ago`, italic and muted, with no bar, so an old reading is not shown as current.
- **Bar:** `aria-hidden`, which is fine because the same ratios are in text and the meter has an `aria-label`.

**Smaller findings:**
- When only `mem` is shown, the line is `mem –` or `mem 1.1×` with no `cpu` placeholder. That is inconsistent with the always-present `mem`, but harmless.
- The units, parts and read-time sit only in `title` hovers, so keyboard and touch users can't reach them. The ratios themselves are visible, so the task still works. Making the figures focusable would be a later improvement.
- `.m-gauge` has `min-width: max-content`. On a narrow machine with few slots, the gauge may be wider than the meter's own width. That is harmless at 10 slots, which the 390px screenshot shows. I could not check it at fewer than 10.

**Done well:** the bar and meter now share one width driver (`--slots`). The bar's hover says which resource binds and spells out the difference between the meter and the bar. The heading line stays compact.
