VERDICT: PASS

## Notes

**What I read**
- Both screenshots (1280×800 and 390×844).
- `intent.md`, `decisions.md` and `build/round-1.md`.
- In `scripts/board.html`: the drawer markup, `render()`, the three open and paint functions, the deploy card and view, and the click and keyboard handlers.

**States I couldn't see.** Neither screenshot has a deploy card or an open drawer, so I judged these from the code. I ran nothing.
- **Opening:** the card is a real `<button>`. A click or the keyboard opens the drawer with the title, badge, exit, `said` line, command, output and the way on. Focus goes to the close button.
- **Every id:** the elements `paintDeploy()` writes to all exist in the markup.
- **Empty output:** each empty stream says "nothing", and a missing command says it wasn't kept.
- **Deploy resolved while the drawer is open:** the drawer says "No open deploy for NNN now." and clears the badge and `said` line.
- **Closing:** Escape, × and the scrim close it, and focus returns to the deploy card.

**Smaller findings** (none blocks reading the deploy)
1. `scripts/board.html:1637`: any change in the board's data rebuilds the deploy view, including its copy buttons. While another run or a seed draft is moving, a keyboard user can lose focus on a copy button between polls, and a text selection in the output would be lost. This drawer can open again now, so this behaviour is reachable again. Repainting only when the deploy's own record changes would avoid it.
2. `scripts/board.html:527`: the pane is labelled "File contents" for screen readers, even when it shows a deploy.
3. `scripts/board.html:1923`: `openDeploy()` doesn't reset the pane's scroll position. After scrolling a long file in a change's drawer, the deploy view may open partway down. I didn't confirm this in a browser.

**What the change does well.** `openDeploy()` now clears `d-row`, so a deploy's drawer no longer shows the previous change's row under its title. Fixing the missing id alone would have exposed that to the person.
