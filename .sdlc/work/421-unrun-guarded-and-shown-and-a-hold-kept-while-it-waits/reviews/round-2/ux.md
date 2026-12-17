VERDICT: PASS

## Notes

All three changes kept from round 1 were made:
- **Stop message:** A `runs/unrun` the ledger once vouched for, now edited or deleted, stops with `UNRUN_CHANGED`. It says to restore the version the script wrote, names the `.before` copy that `runs/edited.md` points to, and says to ship by hand if there is no copy. "Remove it" is kept only for a note the ledger never vouched for. `factory_records.py` has the same wording.
- **Remedies:** `test_the_changed_note_stop_clears_by_its_own_remedy` covers both a delete and an edit: removing the note doesn't clear the stop, and restoring the copy does. `test_a_never_vouched_note_clears_by_removing_it` covers the other message.
- **AGENTS.md:** The `start --for build` sentence now excludes a hold that only still waits (`only_waiting()`).

**Read:** Both round-2 screenshots (1280×800 and 390×844), `intent.md`, `decisions.md`, the round-1 UX review and the round-2 gate record (PASS on attempt 2). I also read the relevant parts of `factory.py`, `factory_records.py`, `tests/test_unrun.py`, `board.html` and the build skill's Step 0.

**States not in the screenshots:** Neither screenshot shows an unrun reply, a changed-note problem or a still-waiting hold. I judged those from the code and tests and ran nothing. Both widths show the existing board intact.

**Smaller findings, none blocking:**
1. `scripts/board.html:464`: an unrun chip's text is still just the role name. "Unrun" comes only from the strike-through and a hover `title`, which a phone or a screen reader may not give. Text like `code unrun` would say it outright, as a CHANGES chip already says `code 1`.
2. `plugins/factory/skills/build/SKILL.md:208`: the "still held until … land" report doesn't say how to stop waiting or build now, which someone who reran the command on purpose may want.

**Done well:** A deleted note now shows the same problem on the board's card that `verdicts` stops on, so the board and the run tell the person the same thing and give the same way out.
