VERDICT: PASS

The change is in `docs/REFERENCE.md` and in how the board shows the new stop text. Neither shows a layout problem, and the two kept changes are in.

- Kept change, `docs/REFERENCE.md:715-717`: the Needs-you stop list now has `stopped: rerun to ask an agent afresh` and `stopped: ship it by hand`. It says `again` is a mend whose reply still has to be read, and `afresh` is the rerun whose yes starts one fresh paid session. Lines 697-699 add that once the fresh session is used too, the only step is `/sdlc:ship NNN`.
- Kept change, `docs/REFERENCE.md:698-701`: `mending` now covers a `mend` or `reask` stop (`agent --task mend` or `--task reask`). The `→ the factory is mending the <role>` line is stated as applying to either.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`.
- At 1280px the six columns hold together. Card 006's red "needs you" text and 013's "now: mending builder" chip both read clearly.
- At 390px the columns stack. Nothing overflows or clips sideways, and the monospace `next:` lines wrap. Card 006's text is not clipped.
- Card 006's red text carries its meaning in words as well as colour.
- The screenshots show only `stopped: rerun to ask an agent again` on card 006. They show nothing for the `afresh` or `hand` wording, so that text is judged from the docs and the fixtures alone.
- Style nit: `docs/REFERENCE.md:702` and `:722` run far past the width of the lines around them. Reflow them to match.
- The change does well to keep the board's existing card, chip and red needs-you styling for the new stop states, with no one-off classes.
