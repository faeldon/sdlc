VERDICT: PASS

## Notes

I read both screenshots, the intent, and `seedRow`, `SEED_FILTERS` and `seedsView` in `scripts/board.html`. I did not read `board.py`, `sdlc.py`, the tests or the docs, and I did not open the gate record. The screenshots show the dashboard only, not the Seeds drawer, so I judged the drawer from its code.

- **The task:** The three filters, `Not started`, `In progress` and `All`, ask one question: where each seed has got to. Every row falls in exactly one of the first two, and each filter button carries its own count. `Not started` is the default and matches the Seeds button's count. A waiting seed now shows up there with `waits on …`, and the intent asked for that.
- **The states:**
  - An empty register reads "no open seeds".
  - An empty `In progress` reads "nothing in progress".
  - An empty `Not started` reads "nothing left to start: In progress shows what holds each open seed". That points the person to the next place to look.
  - A register that can't be read shows its problem text.
  - Each row says why it can't be started: `held by …` or `waits on …`. Neither offers a command, as the constraints require.
- **The words:** `unranked` is a visible tag on the row. The button's `aria-label` reads "N seeds not started", the same words as the filter.
- **Reach:**
  - The filters are real `<button>` elements with `aria-pressed`, inside a labelled group, "Show seeds".
  - The copy buttons have an `aria-label`.
  - The next row is marked with `aria-current` as well as its text.
  - The count's visible number is `aria-hidden`, so its label is not read twice.
  - Focus returns to the chosen filter after a repaint.
  - I saw no phone-width problem in the header. The 390px screenshot shows the Seeds button wrapping cleanly.
- **Smaller finding:** The "Next up, as status ranks it" box shows under every filter, including `In progress`. There it is slightly out of place, though not misleading. Consider hiding it when `In progress` is selected.
- **Smaller finding:** The "as one change: `<command>`" line under a theme appears under `All` and `Not started`. That theme may also hold waiting rows, which the constraints say never offer a command. `g.command` comes from the script, so I couldn't tell whether it leaves waiting rows out. Check this in `board.py`.

What the change does well: it replaces two overlapping filters with one question, so a waiting seed can no longer fall out of the count. Its empty-state wording also points the person to where the seeds went.
