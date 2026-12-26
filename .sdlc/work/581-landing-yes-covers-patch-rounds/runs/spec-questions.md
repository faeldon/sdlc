
**Nits: none taken.**
- **2026-12-25-25** (`closed_on_base()` trusts a commit subject alone) is left: open change 580-far-behind-conflict-to-the-resolver takes it in. R19 and its line are gone.
- **2026-12-25-26** (a resumed proposal on `stale`) is left. Its fix needs `close --check` to report why a proposal is stale, since `_unfinished()` is `scripts/closing.py`'s. This design doesn't edit that sensitive file, and the nit is about landing through pull requests rather than patch rounds.

**The intent's open questions, answered in the design:**
- **Q1, in place or put back and taken again:** in place, keeping the approved order.
- **Q2, a flake outside the change's paths:** the round runs first. A round that changes nothing gates the prefix once more (R10).
- **Q3, how terms are compared:** by two `preflight` readings on the same stack (R13), not by `land-check --asking`'s record.
- **Q4, the cap across base moves:** counted per train, not reset by a move (R11).
- **Q5, the reviewer for a gate round:** the `test` reviewer, with the tip's gate again as the confirmation (R7).

**Your answers, now in the spec:**
- 456's rule changes as Contracts touched says.
- A `--by auto` batch patches in place, guarded by the terms check (R1, R16).
- A cap, loop or terms halt stops the loop for you (R11–R13).
- `[land] probe` isn't run again after a round (R13, Alternatives rejected).
- Failed acceptance checks on the stacked commit still eject (R2).
- R7 stays in this change.

**Where each decision in the design notes went:**
- Asking again when a patch changes the terms the yes showed is R13. A requirement moved or another impact can only surface as a raised decision (Design, *Opening*).
- 3 rounds per change per landing, with `PATCH_FIXES` not counted, is R11. Five rounds is under Alternatives rejected.
- The review is R6–R8: always the reviewer whose finding the round fixes, then by kind, full depth on a sensitive path or past the line limit, run beside the round check. The tip gate still runs the full check (R9).
- Loops in one change halting the train is R12. Loops across changes are 2026-12-26-7's, as the notes say, and not taken here.

**Not taken, and why:**
- The change left out at `train --begin` that needed resolving by hand, and the quote "patch whatever conflict resolution happens". The intent's Outcome covers only kept findings and a red the bisection lays, and the intent wins. A conflict met while stacking is already the resolver's, and one at begin would be its own change. This is the one place the notes reach further than the intent.

**Still open, for a later change:** the retrospective gains the `patch` ejection cause (R5) but no count of train rounds against the person's. The records allow that count.

**Unread:** nothing. The notes name no file or image I couldn't read.
