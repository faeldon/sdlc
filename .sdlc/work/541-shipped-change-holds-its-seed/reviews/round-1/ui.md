VERDICT: PASS

No screenshot shows the change. In `scripts/board.py` it affects only the data behind the Seeds count and drawer: `register()` now passes `analyze()`'s `holding` list to `next_up()`. I found no markup or styling change for it in the parts I searched and read. The drawer is closed in both screenshots, and "Seeds 3" alone can't show that a shipped change's seed was left out.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`, both light theme. Neither shows the Seeds drawer or the dark theme.
- **At both widths:** the header, pills, machine strip and cards show no overlap or clipping in the visible area. At 390px the pills and cards wrap or stack without visible sideways overflow.
- **Done well:** the board gets the fix from the same single `next_up()` call that `status` uses, so the Seeds count, the drawer and `status` follow one rule without new wording or a new visual state.
