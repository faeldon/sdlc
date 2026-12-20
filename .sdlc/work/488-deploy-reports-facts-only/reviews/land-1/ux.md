VERDICT: PASS

- FINDING: The screenshots are the board's index page. The sample board in them has no open deploy, so the deploy card and drawer this change alters aren't in them. I judged those from the code in `scripts/board.html` alone.

## Notes
- **What I read.** I read the 1280 and 390 screenshots, and `scripts/board.html` lines 1130–1195 (`deployCard`, `deployMeta`, `deployEnded`, `deployView`). I didn't read the Python, the docs or the tests. I didn't open `intent.md`, `spec.md` or the gate record, so I haven't checked the drawer against the spec's wording. I judged the board's layout from the two screenshots and the deploy drawer from the code.
- **Task.** A stopped deploy shows a card in the attention band, and a deploy its close is still running shows one in Landing. Both are real `<button>` elements, so the keyboard reaches them. The drawer follows a clear order: the command and how it ended, each stream's last lines, then the way on.
- **States.** The drawer covers each case:
  - Running: "Its close is running it."
  - Close crashed: it gives the rerun command to copy.
  - Stopped: it gives `sdlc.py deployed <NNN>`, plus `/sdlc-factory:land` while a train holds it.
  - No command kept: it says "the deploy command wasn't kept".
  - Empty stream: it says "nothing".
  - Deploy cleared while the drawer is open: it says "No open deploy … sdlc.py deployed cleared it."
- **Words.** The card badge and the drawer badge use the same wording (`deploy · close stopped`), so the two match.
- **Smaller finding.** `board.html:1187`: "Once you've done what it says:" has nothing to point at now that the report is facts only. The "it" probably means the deploy's output. "Once you've fixed what the output shows:" would be clearer. It doesn't block anything.
- **Phone width.** The 390px layout stacks cleanly, and the cards, band and pills stay readable. The drawer's `max-width: 72ch` and `overflow-wrap: anywhere` should stop long output lines from overflowing.
- **Done well.** The drawer shows only the deploy's own recorded fields, and it never guesses what the output means. A single `deployEnded` function says how it ended, and the card and the drawer share the `deployWords` helper.
