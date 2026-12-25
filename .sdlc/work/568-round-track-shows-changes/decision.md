DECISION: READY

**Why:** Every Outcome bullet is built and tested. The sent-back round reads amber on the build, landing, patch and in-progress rows and in the drawer table. The clean round is unchanged, and the step words are unchanged. All five reviewers passed in round 1, and the gate is green on attempt 2. The tests are `test_a_round_that_sent_work_back_takes_the_changes_tone` in `test_board.py` and `test_a_round_that_sent_work_back_reads_amber` in `test_board_browser.py`. The browser test passed in real Chromium. Nothing in the reviews says the spec was wrong.

**Open items:**
- Code reviewer: `tests/test_board.py`, the `_tones` helper's docstring says "by its text". This is a naming point only. {style S low}
- Docs reviewer: `docs/REFERENCE.md:1543`, "as the table's cells do" should say "as the drawer's rounds table does". {docs S low}
- Docs reviewer: `docs/REFERENCE.md:1543`, the new sentence should also mention a patch round's reviews cell. {docs S low}

These are small wording nits with no effect on behaviour. `notes.md` doesn't exist, so no `- [ ]` item is carried forward.

**Decisions to confirm:** None. `decisions.md` doesn't exist, so there are no open defaults or blocking lines.

- SHOWN: The UI reviewer saw no 390px screenshot of the B2 row or the "now" line, and none of the dark theme, the patch row or the drawer table. The UX reviewer also saw no screenshot of the patch row, drawer table or dark mode. Both judged these from the CSS, which only reuses the existing `--changes` and `--changes-bg` variables. This is worth a glance on the board.
- SHOWN: A screen reader hears `✓ reviews 4/4` for a sent-back round, the same as for a clean one. The CHANGES verdict reaches it only through the hover title and the drawer table's text. The intent accepted this on purpose.

- PERSON: Open the board in dark mode and look at a card with a sent-back round, such as 008 or a real change like 565's round B1. Check that the amber reviews and arbitrate cells read clearly. The person at the landing runs this.

**For the person at ship:** Look first at `scripts/board.html`: `saidChanges()`, `stepCell()`'s new tone argument, `pastRow()`, `patchRow()`, `roundRows()` and `roundsTable()`, plus the two CSS rules. After that, look at the one paragraph in `docs/REFERENCE.md` near line 1543. No published interface is touched. The page still builds every node through `h()`. `plan.md`'s Rollback is a plain `git revert`.

- IMPACT: patch — the board's round track and drawer table now show a round that sent work back in the amber changes tone. No command, key or file format changed.
