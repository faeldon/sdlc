VERDICT: PASS

No required changes. The change doesn't block the task, mislead on a state, or leave a control unnamed or out of reach.

## Notes

I read both screenshots (1280×800 and 390×844), `intent.md` and `spec.md`. I also read the controls, collapse and theme code in `scripts/board.html` (markup, CSS focus rules, `applyCollapse`, `paintTheme`, the drawer file list). I did not read the gate record, and I read no Python or test files.

**Task and layout**
- At 1280 the board shows the page the spec describes: the Seeds button first, then the repo line and live dot, then a chip per state with its count.
- Needs you and Stalled sit side by side above the flow, and the Machine strip is one compact row.
- At 390 everything stacks and nothing is cut off. The state chips wrap onto two lines, and the Seeds button, switches and Machine strip all stay reachable.
- The Needs you cards say what is wanted and give the next command, for example "needs you: decide D1" with `next:` below it.

**States**
- Empty states have wording: the strip shows "no step waits for a slot", and there is a "0 of 10 slots in use · no memory reading yet" line.
- The Waiting on others row reads "018 waits on 005 held".
- The CPU figure only appears when a reading has it.

**Reach**
- Collapse-all and the theme switch are real buttons with `aria-pressed` and an `aria-label`.
- The label names the control and doesn't change with its state. Toggling does not make the label say the opposite.
- The card chevron is a separate button with `aria-expanded` and "Details of <change>".
- The earlier-rounds fold is a button with `aria-expanded`.
- File dots are `aria-hidden` and the note is text, so colour doesn't carry the meaning alone.
- The Seeds button's accessible name is "N open seeds".

**Not seen**
- I couldn't see the drawers, the dark theme, collapsed cards or the loading and error states in the screenshots. I judged them from the code.
- The collapsed and expanded states switch `hidden` and `aria-expanded` together.
- The status line still reads "connecting…" and goes to a down state if the poll fails.

**Smaller findings**
- `.card:focus-visible` and `.switch:focus-visible` set `outline: none` and show focus only as a border-colour change (lines 83 and 123). This is subtle for keyboard users. The chevron, state links and pills have a proper outline. Consider a 2px outline there too.
- At 390 the "Seeds" button, the header text and the chips take about 190px before the Machine strip. That's acceptable, but it pushes Needs you below the first screen. The collapse-all switch helps here.

**Done well:** the chevron sits outside the card's own button, so expanding a card and opening its drawer are separate, keyboard-reachable actions. The collapse state is applied in place without a rebuild, so focus survives.
