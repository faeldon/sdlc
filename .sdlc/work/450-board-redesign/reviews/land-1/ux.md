VERDICT: PASS

## Notes
- **Read:** both screenshots (1280×800 and 390×844), `intent.md`, and the controls in `scripts/board.html`. I did not open `spec.md`, the gate record or the diff, so my judgment of the spec's steps rests on the intent's Outcome list.
- **Task:** the attention band puts Needs you and Stalled first, side by side. The header chips, the Seeds button and the Machine, Gate queue and Waiting on others strip are all visible. The 1280px screenshot shows each Outcome item I could check from the intent's list.
- **Phone width:** the header wraps and the chips stay readable. The strip stacks and the cards follow in one column, with Needs you first. The task is still doable at that width.
- **Keyboard and naming:**
  - The Seeds, collapse-all and theme controls are real buttons.
  - The two switches use `aria-pressed` and an `aria-label`.
  - The per-card chevron has `aria-expanded` and a label that names the change.
  - The drawer is `aria-modal` with a focus cycle.
  - File folds use `aria-expanded`.
  - The seed filter pills use `aria-pressed`.
  - `#status` is the one live region, and the progress bar and meter are `aria-hidden`.
- **States:**
  - An empty strip shows text: "no step waits for a slot", "0 of 10 slots in use · no memory reading yet".
  - The Seeds drawer says "Nothing ready to start next."
  - I did not see an empty column, a loading state or a fetch error, because the screenshots show a populated board. From the code I did not find a blank region.
- **Smaller points:**
  - The chevron and the Raw toggle are not visible at the screenshot scale. The tiny `▾` chevron on each card is a small touch target at phone width.
  - Cards 011 and 006 fall onto a second row at 1280px, but the Needs you column stays first.
  - The collapse-all and theme buttons use the glyphs ☰ and ☾. Their labels are fine, but the glyphs are not obvious on sight.
- **Done well:** the needs and stalled boxes keep their words ("needs you: decide D1", "stalled at gate since 09:00 UTC: /sdlc-factory:build 017") with the next command shown. Colour never carries the meaning alone.
