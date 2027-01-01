
Resolved:
- **How an unchecked note is marked.** Its own line, `- UNCHECKED: <what> — <why>` (R1, R2). This is the intent's recommendation: the script matches a shape and never judges words. It is still the person's call, and the other choice, a mark on `- SHOWN:`, is weighed under Alternatives rejected.
- **The commit's heading.** `Approver's notes:` for plain notes, plus `Approver's notes on what went unchecked:` for the other kind, the same for every `by` (R7). This is the intent's recommendation, with a second heading so the kinds stay apart in history. If the person would rather have one paragraph with unchecked notes marked inline, R7 and R6 change, and nothing else.
- **Decisions written before the change.** Read by the new rule: all plain, no signal. No version is stamped (Design, *Old decisions*). This is the intent's recommendation. The release-notes line is left to the person at `/sdlc:release` (Verification), since it isn't a check the factory can run.
- **"The land skill and the approver's prompt stay within their budgets."** The code answers half of this: the land skill has a 33,000-byte budget, held unchanged (R9). The approver's prompt has no byte budget in the suite, so R1 holds it to defining the line once, by a `checks.md` grep, rather than adding a budget the intent didn't ask for.

Left for the person:
- **In-flight decisions.** Approvers run before this change lands wrote every note as `- SHOWN:`, including notes that say a reviewer didn't check something. Once this lands, those changes' landings can pass themselves under `[land] auto`, with the notes only in the report. If that is unwanted for the few days' worth, the choice is to land those changes before this one, or to turn `[land] auto` off until they're through. Nothing in the spec does either.
- **What `shown` means in `signals=` from now on.** It narrows to unchecked notes while the word stays the same (Contracts touched). A retrospective that counts `shown` across this change's landing date would mix the two meanings. Say if you want that named in REFERENCE's *Metrics*, or left as the release note.
- **Autopilot's own end-of-run summary.** The report requirement is met by the train's exit JSON and the land skill's Step 4 (R8, R9). Autopilot reads the same exit JSON, but no requirement makes its summary list the notes, since the intent names only "its report". Say if autopilot's summary should list them too.
- **Overlap with changes being built.** The notes say 835 edits `_relanded_by_person()` and 828 edits `land_signals()`, both in `landing.py`. This spec needs no change to the first and edits the `shown` block of the second. A conflict there is the train's resolver's to settle, or the person can order the landings.

Design notes accounted for:
- "Draft this apart from 2027-01-01-8": taken. This spec changes when a landing asks, which that one promises not to, and it touches nothing of it.
- "Notes that say more than information should hold a landing, as a look": the supervisor's first reading, replaced in the notes themselves and rejected here (Alternatives rejected, the look option) in favour of the intent's "makes the landing ask, and nothing more" (R4, R5).
- "A landing that approves itself carries its notes as shown to nobody": taken, as a heading true whoever landed (R7).
- "Turned down: fewer notes": under Alternatives rejected.
- "`Approver's notes:` needs no rule about who landed": taken (R7, Alternatives rejected).
- No disagreement between the notes and the intent remains: the notes' later section already replaces the look reading, as the intent does.
- The notes name no image or file outside the repo, so nothing is unread.

Nits: the prompt offered none, and the intent names none, so none are taken in and the Requirements section has no `Nits taken in:` line.
