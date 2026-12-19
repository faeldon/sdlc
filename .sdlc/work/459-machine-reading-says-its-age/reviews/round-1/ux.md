VERDICT: PASS

## Notes

I read both screenshots (1280 and 390 wide), `intent.md`, and the `machineLine()` code and its CSS in `scripts/board.html`. I did not read `sdlc.py`, the tests, the docs or the gate record. I judged the `status` Machine line, the `dur()` change and the tests only from the intent. R1 and R2 say 457 takes `dur()`, so I didn't ask for it here.

- **The screenshots show only the "no reading" state.** `mem –` carries no age, which is right because there is nothing to age. I judged the fresh and stale states from the code, not from a screenshot.
- **Fresh reading.** It keeps the old words and adds ` · <age> ago`. `now` is `st.at`, and the call passes it (line 1335).
- **Stale reading.** Past 300 s both the `cpu` and `mem` spans say `stale`, are muted and italic, and the bar is left out. Muted colour plus the word `stale` means the state isn't carried by colour alone. The exact `read at` stamp stays in the title.
- **Pressure.** A stale reading never shows the `over` colour or `pressure`. That is the failure 2026-12-19-17 described.
- **Layout.** The headline wraps (`flex-wrap`), so the longer text fits at 390 wide.
- **Smaller points.**
  - On a stale reading the `cpu` word is `cpu stale` with no age of its own. The `mem` span carries the age, so one age covers both. This is fine.
  - If `r.at` can't be parsed, `age` is NaN, so the reading is neither stale nor aged. That falls back to the old display, which is acceptable.
- **What it does well.** The stale bound is a named, commented constant. Staleness is stated in words, not only in colour.
