VERDICT: PASS

## Notes

I found nothing Critical or High, and nothing that needs a CHANGE or a decision.

**Where outside data comes in.** The one new input is the approver's reply, which is model output. `factory.py` writes it into `decision.md`, and `run_records.unchecked_items()` reads it back. I checked it against each risk:

- **Spoofing and tampering.** The approver could already let a change land unseen, by writing READY with no `- SHOWN:` note. It now has a second way, writing `- SHOWN:` where `- UNCHECKED:` belongs. That is the same power it had, not a new one. The approver still has only `Read`, `Grep` and `Glob`, and the real controls are untouched: escalations, open findings, looks and every other signal.
- **Hiding one kind of note inside the other.** `_note_items()` (`scripts/run_records.py:1100-1115`) stops a note at the next line of either kind, and it scans every line at any indent. So an `- UNCHECKED:` line nested under a `- SHOWN:` one is still read as its own note and still raises the signal (`landing.py:2046`). It can't be swallowed into the plain note's text. This is the right defence for R2, and the parametrized test covers it.
- **Elevation of privilege.** `land --by auto` still refuses any change with a signal (`landing.py:3572`). Autopilot's holds don't change (R11). An unchecked note still counts `shown` toward change risk. No signal kind was added or dropped, so old `signals=` trailers read the same.
- **The commit message.** The note text goes into the commit body as before, one line per note, each starting with `- `. Inner lines are joined with spaces, so a note can't fake a trailer or the `Sdlc-Landed` line. This is how it already worked under the old heading.
- **The train report.** `_train_notes()` (`landing.py:5117`) follows the same pattern as `_train_cleared()`: it reads the train state, changes this change's own entry, and writes only while the change is live. `unseen_notes()` leaves out any change a person's yes covered. So the exit JSON shows nothing the commit doesn't already hold, and it reaches no new reader.
- **Repudiation and information disclosure.** The commit headings no longer claim that a person saw the notes, because `by=` already records who landed the change. That makes the audit trail more accurate than before. No secrets, logs or dependencies are touched.

**Info.** Whether a note stops the landing now rests on how the approver labels it, with "when unsure, use `- UNCHECKED:`" as the only guide. A drifting approver would fail open, so the change lands, rather than closed. It still can't hide a finding, because findings are ledger lines and looks, not notes. This is a trade-off the intent accepted, not a hole.

**What I checked.** I read `intent.md`, `spec.md` and the full diff. I went through every `shown` reader in `landing.py`, `train.py`, `autopilot.py` and `metrics.py`, plus `train_names()`, `write_train()` and `_train_cleared()`. The gate record `build/round-1.gate.md` shows PASS for `./check.sh --round --remote`, with `Scope: round` and exit 0. I didn't run the gate or any tests myself.
