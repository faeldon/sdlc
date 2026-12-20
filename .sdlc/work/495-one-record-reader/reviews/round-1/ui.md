VERDICT: PASS

The change touches no stylesheet or markup. `scripts/board.py` moved only its record reading to `run_records`, so the board should look the same. I judged the screenshots against that.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. I didn't open `scripts/board.py` or any stylesheet, so the "no visual change" call rests on the screenshots and the changed-path list.
- At 1280px the layout holds together: the header pills, the machine, gate-queue and waiting strip, the Needs-you cards and the workflow columns all line up. The cards read clearly.
- At 390px nothing overflows or scrolls sideways. The pills wrap, the strip stacks into one column, and the cards go full width.
- The red, amber and green status text is always paired with words, so colour isn't the only cue.
- I only had the light theme to look at. The dark theme wasn't shot, so I can't comment on its contrast.
- The board's data renders fully, with status lines, round chips (B1/B2) and the machine strip. That suggests the record reader still feeds the page correctly.
