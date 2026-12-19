VERDICT: PASS

## Notes
- **What I read:** both screenshots (1280 and 390 wide), `intent.md`, and the deploy code in `scripts/board.html` (`deployCard`, `deployMeta`, `deployView`, `copyable`, and the open/close wiring).
- **Screenshots:** the fixture has no open deploy, so neither screenshot shows the new card or drawer. I judged them from the code. The screenshots do show the rest of the board still lays out properly at both widths, and I saw no regression there.
- **Task:** the card opens a drawer with these parts, in this order:
  - the steps, as a numbered list with a copy button on each;
  - what ran, with its exit;
  - the last lines of stdout and stderr;
  - the way on: `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` only while a train is stopped on the change.

  This covers each outcome the intent lists.
- **States:**
  - Owed shows "your steps".
  - Failed shows a red line with the failure and a hint on how a host marks a step as the person's.
  - Pending shows "not run yet" and says to rerun close.
  - An empty stream shows "nothing".
  - A missing command shows "the deploy command wasn't kept", so an old record still reads.
  - If the deploy is cleared while the drawer is open, the drawer says so ("No open deploy… `sdlc.py deployed` cleared it") instead of going blank.
- **Reach:**
  - The card is a real `<button>` with `data-deploy`.
  - Copy buttons are real buttons with `aria-label="Copy command"`.
  - Focus returns to the card after the drawer closes (`heldDeploy`).
  - The drawer view is capped at 72ch and wraps long text, so it should read at phone width.
- **Smaller points:**
  - Each step's copy button has the same label, "Copy command". With several steps a screen-reader user can't tell them apart. Naming the step, for example "Copy step 2", would help. This is a nit, not blocking.
  - `OWED_HINT` appears both on the failed card and again in the drawer. That is intended by R12 and harmless.
- **Done well:**
  - The state is in plain words ("your steps" instead of "deploy failed").
  - The drawer ends with a copyable next action.
  - The card still shows the summary sentence the intent said to keep.
  - It is clear that the board writes nothing, because every action is a command to copy.
