VERDICT: PASS

## Notes

**What I read.**
- Both screenshots: `index-1280x800.png` and `index-390x844.png`.
- `intent.md`.
- The new and changed parts of `scripts/board.html`: `patchRow`, `patchBuilds`, `roundRows`, `deployWords`, `deployCard`, `deployEnded` and `deployView`. I also grepped `scripts/board.py` for the patch and handover code.
- I did not open `spec.md`, the gate record `build/round-1.gate.md`, or the Python changes in `sdlc.py` and `closing.py`. The verdict rests on the board page and the intent, not on those.

**What I couldn't see.** Neither screenshot has a patch round or a waiting deploy card. The fixture only shows B rows and a `now: done` line. I judged those states from the code. Please read the first two points below with that in mind.

**Task check against the intent's Outcome:**
- **Patch round:**
  - A `P<k>` row sits between the B and L rows and has build, gate, review and end steps.
  - The `→ now: patching · <step>` line replaces the build and landing line while the round runs.
  - A `P<k> builds: D6, R1` line shows ids only.
  - A collapsed card gets a `patching · <step>` pill.
- **Deploy handed to the person:**
  - The card badge reads `deploy · waiting on you`.
  - The drawer says `handed to you (exited N)`.
  - If the deploy printed a command, the drawer shows it in a copy button, as text only. It then offers `sdlc.py deployed <NNN>`, and `/sdlc-factory:land` when a train holds the change.
  - This avoids the "reads as a failure" problem in the intent.

**Smaller findings, none blocking:**
- `board.html:874`: a stopped patch round shows its reason only in the cell's `title`. Keyboard and touch users can't reach it, and the same goes for the review and gate titles. The B rows already work this way, so I'm not asking for a change.
- `board.html:875`: a patch round that is still running has an empty "end" cell with no text, just a title. It reads as a blank pill beside the other steps. This is minor.
- `board.html:885`: the `P<k>` label has no title, but B and L are the same, so it matches the rest of the page.
- The mobile layout is unchanged. The rows wrap the way the B rows do in the 390px screenshot, so the task can still be done there.

**Done well.** A waiting deploy and a stopped deploy now read differently on the card, in the drawer and in the next step. The person's command is copyable and never run, and the page builds every node with `h()`, so the board stays read-only.
