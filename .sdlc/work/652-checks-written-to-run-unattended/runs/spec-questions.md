
Open questions resolved:
- **Which step refuses?** Neither of the intent's two candidates. It is the existing `fix` step, named by `verdicts` in the same round, before the gate and review. The handback is ruled out by the code: a builder edit after `decision.md` is a stop (`run_state.py:293`, 406 R5). The kept-line option costs a review round and fails at the round limit. **This departs from the intent's recommendation, so it is yours to accept or send back.**
- **Should the list gain `tr`, `<` or `\`?** No, as recommended (R10, Alternatives rejected).
- **Does autopilot's hold change?** No, as recommended (R10). `autopilot.py` isn't edited at all, because reusing `fix` needs no new step in `AUTOPILOT_STEPS`.

Left for you:
- **R9 reaches into core `scripts/sdlc.py`**, which the intent's Affected list doesn't name. Core's 605 warning currently tells you to fix a phrase grep with `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`. That is the shape this change removes, and the factory would then send it back. I included it so the plugin stops contradicting itself. Strike R9 if core should stay untouched; then the warning keeps advising a shape the factory sends back.
- **A told check left off the list doesn't stop the run.** The precheck holds it and you run it at landing, as today. The intent's "doesn't reach `stage: test` as it stands" is read as "never without the builder being told". The other reading, a stop until the builder rewrites or explains, is in Alternatives rejected. Say if you want that stricter version.
- **Cost attribution.** A checks-only `fix` is billed under the existing `gate-fix` purpose. A purpose of its own would touch `run_records` and the retro's figures. Say if you want the spend apart.
- **The extra gate run.** A tell after the builder's own green `check` voids that check, so the gate runs once more. Excluding `checks.md` from the gate's digest would save that run, but it changes what the gate vouches for, so I left it out.
- **648 overlaps.** It edits the same template and `builder.md` lines (errexit). Whichever lands second keeps both; R1's absence shape holds under errexit.

Design notes: every decision in them is accounted for. The numbers are the Problem's context. The three shapes are R1 and R2. Widening for `$(...)`, loops and `case` is rejected. The "safe additions" (`tr`, `<`, `\`) are rejected, not taken. "The refusal lives in the factory" is in Design and Contracts. The `$SDLC_BASE` checks staying with you is R7. Autopilot's hold as the biggest stake is R10, unchanged. The link to 2026-12-28-8 is 648, named above. One wording difference, not a conflict: the notes say "refusal at handback", while the intent and this spec put it before the approver; the code rules out the handback. The notes name no image or file I couldn't read.

Nits: the prompt offered none and the intent names none, so the Requirements section has no `Nits taken in:` line.
