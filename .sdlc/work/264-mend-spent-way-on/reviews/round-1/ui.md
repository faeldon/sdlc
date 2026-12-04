VERDICT: PASS

The change touches no stylesheet or board page code. It changes the factory scripts, prompts, docs and tests, plus two board fixtures (`runs/stopped.md`). The screenshots show the board rendering those fixtures, so I judged them for layout only.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. I did not read `intent.md`, `spec.md`, the gate record or the styling files, because no styling file changed.
- At 1280px, the card for 006 shows its "stopped: rerun to ask an agent again" reason in red under "needs you". The "3 problems" disclosure and the next-step text fit inside the card with no overflow.
- At 390px the layout collapses to a single column. The 006 card and its long `next:` line wrap cleanly, with no clipping or sideways scroll.
- The 013 card's "now: mending builder" chip uses the same outlined style as the other "now:" chips, so it matches the cards around it.
- The red "needs you" text is readable. The state is also in words ("stopped:", "decide D1"), so nothing depends on colour alone.
- Only the Needs You column is visible at 390px, so I could not check the other columns at that width. This is not a finding.
