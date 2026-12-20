VERDICT: PASS

- FINDING: The screenshots show no deploy card, because the fixture has no open deploy. I judged the deploy card and drawer from `scripts/board.html` alone. Nobody has seen them rendered at either width.

## Notes

**Read:**
- Both screenshots (1280 and 390 wide).
- `intent.md`.
- The deploy card and drawer code in `scripts/board.html`: `deployWords`, `deployCard`, `deployMeta`, `deployEnded`, `tailBlock` and `deployView`.
- The drawer's empty case at line 1862.
- I did not read the changed Python, the docs or the gate record. I judged the change from the intent and the board's JavaScript only.

**Screenshots:**
- Both show the existing board with no deploy cards. The 390px layout stacks the header, the strips and the cards, and the task stays usable.

**States, judged from the code:**
- **Running:** a card in Landing with the badge "deploy · deploying". The drawer says "Its close is running it." There is nothing to do, which is correct, and it no longer advises a second deploy.
- **Close crashed:** the badge reads "close stopped". The drawer says "Rerun /sdlc:close N" and offers it as a copyable command.
- **Stopped:** the drawer shows the command, how it ended (exit code, timed out, or never ran with why), and each stream's last lines verbatim. It then gives `sdlc.py deployed N`, plus `/sdlc-factory:land` only while a train holds it.
- **Empty and gone:** an empty stream reads "nothing". A drawer left open after `deployed` clears the record says "No open deploy…". A missing command also has wording.

**Smaller findings:**
- `deployCard` is a real `<button>`, and the focus restore at line 1617 keeps keyboard focus across repaints.
- The drawer's `pre` blocks have no explicit scroll or wrap rule. I didn't see `overflow-x` set for `.deploy-tail`, so 300-character lines on a phone may overflow. `.deploy-view` sets `overflow-wrap: anywhere`, which probably covers it.
- "Once you've done what it says:" points at the host's output above it, which suits the facts-only intent. When both streams are empty, "what it says" has nothing to refer to. That case is minor.

**Done well:** the change shows only facts and replaces the guessed advice with a fixed set of next steps. The running and crashed-close states are now told apart, which removes the risk of a second deploy.
