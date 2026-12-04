VERDICT: PASS

This change touches no page markup or stylesheet. Every changed path is plugin code, docs, prompts, test fixtures or tests. The one UI effect is the board's text for stopped and mending runs, which the screenshots show.

## Notes

- I read `index-1280x800.png` and `index-390x844.png`. I did not read `build/land-1.gate.md` or the diff itself, so this review rests on the screenshots alone.
- The board looks consistent at both widths. The column headers, card chips, red "needs you" text, monospace "next:" lines and the stage pills (`now: mending builder`, `now: reviews 1/2`) match each other.
- At 390px nothing overflows or scrolls sideways. The header wraps cleanly and the cards stack in a single column.
- Card 006 shows "stopped: rerun to ask an agent again", and the "3 problems" disclosure is visible and readable. Card 013 shows "now: mending builder".
- The red text on white and the green pills are readable. The stopped state is said in words as well as colour.
- The change does a good job of keeping the stopped-run wording the same as the card's "next:" line (rerun `/sdlc-factory:build 006`, or `/sdlc:ship 006`), so the person is told what to do.
