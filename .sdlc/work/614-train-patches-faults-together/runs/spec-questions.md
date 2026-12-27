
**Resolved**
- **Is "touch no common path" checked on the rounds' diffs alone, or also on the files the evidence names?** On the rounds' diffs alone, as each round ends and before any amend, as the notes record from your discussion (R7). Checking the evidence's files is under Alternatives rejected.
- **The nits.** No nit is taken in, so the spec has no `Nits taken in:` line.
  - **2026-12-27-4:** left to 620-factory-git-stderr-and-spike-hint, which builds it. R20 of the first draft is gone. 620 edits `factory.py` too, so whichever change lands second restacks over the other in the train.
  - **2026-12-27-2:** left to 604-marshal-adds-ready-changes, which takes it in and retires it. R19 keeps the whole-line rule for this change's new `EVIDENCE:` readers, without the nit's id. Both changes extend `test_fault_evidence_is_a_whole_line_of_its_length` and edit the marshal's code in `train.py`, so the second to land meets the first's edits there.
- **The notes' decisions:**
  - Each fault proven without a bisect is R2.
  - "No common path, checked before any amend" is R7.
  - The fallbacks for a conflict and for a red tip are R8–R10.
  - Keeping this apart from 596 holds: 596 has landed, and this change builds on its marshal code in `train.py`.
  - "A builder builds on main plus the changes below it, never above" is R4.

  No decision in the notes goes untaken, and they name no file or image I couldn't read.

**Where the spec goes past the intent or the notes**
- **A conflict at the restack (R10).** The intent says a restack conflict falls back to rerunning the later round. Because R7's check runs before any amend, a conflict after a pair can only be between the lower round's code and the upper change's own code, which the serial path meets too. So it goes to `resolve`, as today. If you'd rather such a conflict set the upper round aside, that costs a round and saves a resolver session.
- **A red tip (R9).** The intent says a red holding either fault's evidence reruns "the later round", and the spec does that literally: the lower round already passed its own gate on its prefix. If you'd rather a red holding only the lower fault's lines took today's bisect, that is a one-line change.
- **The upper round gated at the tip (R6).** Nobody discussed this. It follows from your point that level 2's tree holds level 1's commit from before its patch, and it changes 581 R6 for that round alone (Contracts touched).
- **"Within the time `stage` takes today."** Read as file reads plus one `git diff` per other open change, with no agent, no gate, no host command and no network (R15). It is checked by what runs, not by a timer.

**Left for you**
- **Three or more faults at once:** capped at two here. Allowing every proven fault whose rounds share no path would save one more gate per extra fault. But the worst case grows to today's cost plus one round per extra fault, and the "no common path" check becomes pairwise.
- **The board:** the facts go only to `stage`'s and `patch-verdicts --record`'s output. Showing them on the board too would mean `board.py` reading the machine history and the load average, which it doesn't today. That is one more reader in a server that writes nothing, and it extends the factory README's *What sdlc reads and writes of the factory's*.
