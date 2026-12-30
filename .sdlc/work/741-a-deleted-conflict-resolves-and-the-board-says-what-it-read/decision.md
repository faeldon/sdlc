DECISION: READY

**Why:** All four faults and the nit are built, and each has a test that failed on the old code. All five round-1 reviews are `VERDICT: PASS`, and the gate record is green. The only open findings are low-value rewrap and doc nits. The ledger has one open default, D1. It follows the intent's "an unvouched gate never reads green" and is not a risk. I read the reports and reviews only and ran nothing myself.

**Open items:**
- None. F1–F7 are nits, already dispositioned `minor` in `findings.md`.

**Decisions to confirm:**
- CONFIRM: D1: The build shows `gate –` on a finished track (a decision at `test`, or `handback`) when its last round has no vouched `PASS` record. This follows the intent and spec, and the code reviewer accepted it. It is a board display rule that writes nothing, so the person's yes at the landing is enough. I don't settle it myself because it is a policy choice about what the board shows.

**What the person should see at the landing:**
- SHOWN: 17 existing board tests were changed through `_run_at()`, which now writes a vouched `PASS` gate record for a run that is past its gate — it shows the new gate rule held up against the existing suite.
- SHOWN: `preflight`'s `context` part gains a `reviewed` field, and its `docs` list may now name more than before — this is a contract the intent's *Affected* section already names.

**For the person at ship:**
- Start with `scripts/sdlc.py`: `cmd_resolve()` and its new helper `_unmerged_stages()`, then `_context_report()`.
- Then `scripts/run_records.py` (`_card_text()`, `gate_of()`) and `scripts/board.py` (`_gate_as_recorded()`).
- The one published interface touched is `preflight`'s JSON, which gains `reviewed`. The person approved it in `intent.md` under *Adds or removes* and *Affected, Contracts*.

- IMPACT: minor — `preflight`'s `context` part gains a `reviewed` field, and a ship by hand can now resolve a conflict by deleting the file. The board also names a file it can't open instead of failing.

`notes.md` does not exist, so no `- [ ]` items need a disposition.
