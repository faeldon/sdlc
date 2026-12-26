DECISION: READY

**Why:** All five round-1 reviewers returned `VERDICT: PASS`. The code review's findings, F1 to F3, are nits, and each is already weighed `minor` in `findings.md`. The only departure from the Approach is the wording of one card prefix, and the intent's open question explains it. I didn't open `build/round-1.gate.md`, so I haven't checked the gate result myself.

**Open items:**
- None. The F2 and F3 wrap nits in `docs/REFERENCE.md` are `minor` in `findings.md`.

**Decisions to confirm:**
- SETTLED: D1: The intent's open question recommends that the card and the need agree. `needs_of()` already opens a begin stop with `the landing stopped at begin:`. Begin's problem already starts `left out of the train:`, so the Approach's literal prefix would say the same thing twice. The card's wording is board text only. It changes no contract, and a person reads the choice in the diff.
- D2 and D3 are `finding` lines. They ask nothing of the build, and the landing shows them.

**What the person should see at the landing:**
- SHOWN: The begin card opens `the landing stopped at begin:`, not the Approach's `the train left it out at begin:` (D1, D2). It is a small edit if you want the Approach's prefix.
- SHOWN: The card quotes the stop's problem with its commas. `needs_of()` swaps them for semicolons because `status` joins needs with commas. The wording is the same, and only the punctuation differs (D3, F1).

**For the person at ship:** Look first at the `landing.get("stopped")` branch of the next step in `scripts/board.py` (near line 1465), then at the two tests for the begin stop and for another stop. No published interface was newly touched. The board still writes nothing, and every other stop's words are unchanged.

- IMPACT: patch — a change `train --begin` left out now shows a card that names the way on, where the card used to name a close or ship by hand that can't work. Nothing else anyone receives changed.

`notes.md` doesn't exist, so no `- UNDONE:` items are carried.
