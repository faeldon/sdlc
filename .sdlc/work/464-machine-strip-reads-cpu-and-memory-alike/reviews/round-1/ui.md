VERDICT: PASS

The screenshots show the Machine strip only in its empty state, as `mem –` with the empty meter. No screenshot shows the new `cpu <r>×` figure, the `over` or `critical` colours, the `stale` wording or a filled bar, so I judged those from the CSS and JS alone and did not see them rendered.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`, and grepped the Machine strip's CSS and JS in `scripts/board.html`.
- At 1280px the heading `MACHINE` sits on the left of the strip and `mem –` at the meter's right edge. Both sit level with the gate-queue and waiting-on-others headings.
- At 390px the strip stacks into full-width rows. Nothing overflows, clips or scrolls sideways, and the meter spans the card width.
- The new styles use the board's own tokens (`--muted`, `--wait`, `--stop`, `--bar-cpu`, `--bar-mem`). Both the light and dark themes define the two bar colours.
- `m-cpu` and `m-mem` share one rule block, so there is no one-off class beside an equivalent one.
- State is carried by words as well as colour (`stale`, the `×` ratio) and by bold weight for `over` and `critical`, so nothing depends on colour alone. The bar is `aria-hidden`, and the figures carry the same information as text.
- One thing to check once a reading is present: `m-mem.stale` is muted and italic, which could read as faint at the 11–12px size. That depends on a reading the fixture lacks, so I am not raising it as a change.
- The change does well to make the bar bind on the higher of the two ratios, memory winning a tie. Its hover title says what it binds on and that it measures the whole machine, not just the factory's steps.
