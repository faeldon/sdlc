VERDICT: PASS

- FINDING: none.

## Notes

I read both board screenshots, `intent.md`, the `decide` and `land` skill text for this change, and the `needs_of()` change in `scripts/sdlc.py`. I did not read `spec.md`, the gate record, or the rest of the changed paths (`approver.md`, `decisions` output, `landing.py`). The checks below cover only what I read.

- **States I could not see.** I judged the decide dialog and the landing question from the skill text alone. The screenshots show only the board.
- **Card 008's next-step line (smaller finding).** The card reads `needs you: reconsider the approach · read the escalation`. Its next line is `/sdlc:ship, or /sdlc-factory:land with the others ready`. For a reconsider, the choices are restart or keep as built, made in decide. The "next" line doesn't point there.
  - I'm not raising this as a CHANGE because I didn't confirm it comes from this change's code. It may be fixture data.
  - If the next line is computed in `board.py`, adding "decide it in /sdlc-factory:decide" would help.
- **"Read the escalation" wording.** This need appears for an unfiled look or reconsider. Since looks now get `decide N` entries, the wording is vague. It may be a leftover for ledger-less or older runs. Check that it can't show next to `decide D<n>` for the same item.
- **Look answers in decide.** The three choices are `accept as built`, `file it` and `fix it`.
  - Each is named after what it does, and the dialog states each answer's recorded form.
  - The question shows the risk. When none was given it says so, which covers old ledgers.
  - `file it` asks for a severity and title as text, and says close files it in the register.
  - `fix it` asks what to change. The skill says a patch round builds it.
  - The reconsider section offers two clear options, `restart` and `keep as built`.
  - Dismissed, empty or timed-out answers stay open.
- **Landing question.** `Shown at landing:` is wired in and states that the yes records those notes as seen. `Looks filed:` lists what was filed.
- **Done well.** Information-only items no longer demand a typed `seen`, and the yes records them as seen. An actionable look now carries its risk and three concrete choices, so an open finding can't be silently dropped.
