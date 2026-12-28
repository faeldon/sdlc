
Resolved:
- **Keep the builder's report, or refuse the step?** Both. The session's own write is kept when it holds `## Evidence` and no reply does (R1–R4). Separately, a patch round whose report lacks a `- BUILT:` line for an answer it was given gets one mend, then stops (R5–R7). Keeping fixes #658's shape at its cause. The check catches the shapes nobody has seen yet, at the cost of one mend.
- **How does the landing know a patch round fixed a nit?** By the person's own direction words of a done patch round naming the finding's `F<n>` from `findings.md` (R12–R14). A patch review's silence doesn't count: it reads only the round's diff, is never sent earlier nits, and may not run at all. A builder's line doesn't count either: it is a model's word. **This differs from the intent:** its Outcome gives "its role's patch review no longer raises it, or the round names it as built". I read "the round names it" as the round's own ask (the person's words) and rejected the review's silence. If the person meant a builder's line naming it, that needs their call against the "never on a model's word" constraint.
- **Code facts behind the two faults:**
  - #658 reaches `done` because `evidence_problems()` reads only the evidence record, never the report's lines (`evidence._judged()`). A report with no `## Evidence` still passes, and `unbuilt_answers()` then finds no `BUILT` line.
  - A nit not named by its `F<n>` (described in other words) is still filed, as today.
- **After the BUILT mend, `stop` or `done`?** I chose `stop`, matching every "still fails after its mend" in `patch_verdicts()`. `done` would land the round and leave `needs you: build answers` for the next one, which is today's cost.
- **Train rounds.** The BUILT check covers any round whose ask names answers, and the `answers` prompt part now asks for the lines (R7). A train ask that names no answers is unaffected.
- **Offered nit 2026-12-28-28** (unlink each wanted PNG before shooting; S, med; `factory.py`): **taken** as R15. It is cost S and the design edits `factory.py`. No other nit was offered.
- **Design notes** (2026-12-28-22, the supervisor's reading, not discussed):
  - Keeping the list as it is and giving `slot_free()` its own path rule → R8, R10.
  - Taking regular files and refusing `/dev` and anything that isn't one → R9, which also refuses `/proc` and `/sys`, where Linux shows endless or costly "regular" files.
  - Their care about "a huge file" → **not taken**: no size bound (see Alternatives). Reads inside the checkout have none, and the pool grants nothing.
  - The notes name no image or file I couldn't read.

Left for the person:
- **The approver's `- SHOWN:` note about a nit a patch round fixed.** The spec leaves it as it is, shown at the landing and recorded as seen.
  - Keeping it: the person sees a note about something already fixed, and nothing is filed.
  - Dropping it: the script has to match the approver's free text to the finding, a model's text. Or the approver has to be rerun after a patch round, which a patch round never does today.
- **Slot-free reads of outside files.** This makes `tail -f /tmp/<log>` slot-free, as `tail -f ./<file>` already is inside the checkout. If an endless read outside the checkout should hold a slot, `tail -f` needs a rule of its own, inside the checkout too.
- **High-value or `L`-cost nits a patch round fixed.** These are carried to notes.md as undone items. This spec leaves them as they are; the approver's undone-note dispositions still show them at the landing. Say if they should be ticked too.
