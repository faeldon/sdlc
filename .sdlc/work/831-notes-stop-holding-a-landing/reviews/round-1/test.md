VERDICT: PASS

No finding needs a change. Every requirement has a test or check that would fail without it. I did not run any tests: I read the diff, the gate record and `checks.md`, and the gate already ran the suite.

- **R1:** Check section `## The approver's prompt defines the unchecked note once` greps the prompt for the form, the when-unsure clause and the never-escalate clause. Its second grep looks for two occurrences of the form and passes only when it finds none, so it fails if the form appears twice.
- **R2:** `test_both_kinds_of_note_read_apart` covers five mixed shapes: nested either way, in backticks, wrapped and repeated. It runs both `sdlc.run_records` and `factory.run_records`. Each case asserts the two lists, so a note read as the other kind fails it.
- **R3:** `test_plain_notes_alone_let_the_batch_pass_itself` asserts no signal, `clear` true and a `by=auto` commit that still carries the notes.
- **R4:** `test_an_unchecked_note_keeps_the_batch_from_passing_itself` asserts the batch is not clear, the signal kinds are `["shown"]`, the text is `notes on what went unchecked: 1`, the land is refused, and no `Sdlc-Landed` commit is made.
- **R5:** The ESCALATE test now runs over shown, unchecked and both kinds. It asserts `escalation_reasons` is empty, `unreasoned()` gives `[NO_REASON]`, and no ledger line is filed.
- **R6:** `test_shown_notes_are_asked_shown_and_committed` checks both heads in the dialog, in order, and the absence of `Shown at landing`. It checks the question's clause for each kind alone and for neither. The ordering test puts both heads before `Findings to read:` and `Looks filed:`.
- **R7:** `test_the_commit_words_the_notes_alike_whoever_landed` runs over `person`, `auto` and `autopilot`. It asserts the two paragraphs in order before `Findings seen:`, no `Shown at landing`, and the same message on a rerun.
- **R8:** `test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw` runs for `auto` and `person`. It compares the exit JSON's `notes` with the paragraphs read back from the landing commit, and expects `[]` for `person`. The marshal-joined change is covered in `test_train_marshal.py`, where only the joined change's notes appear. Both tests use plain notes only, so an unchecked item in the report is never compared with its commit.
- **R9:** The two checks plus the skill budget test cover it, and the gate passed.
- **R10:** `test_autopilot_lands_shown_notes_as_its_own` now runs over plain, unchecked and both. It asserts plain notes give no `shown` signal, unchecked ones give one that counts in change risk, and `shown` stays in `SIGNAL_KINDS` and `LANDED_SIGNALS`.
- **R11:** `test_the_approvers_notes_add_no_hold` compares `hold_causes()` with and without notes, on both a READY and an ESCALATE decision.
- **R12:** The case-sensitive grep for the old heading and the old signal words exits 0 only when it finds nothing. Separate greps confirm the README and REFERENCE name `- UNCHECKED:` and `Approver's notes:`.

**The checks:**
- All three `checks.md` sections are greps that only change the tree if the prose is reverted.
- None of them writes to the tree.
- I expect each to pass against the current code.
- The section for R1 uses whitespace-tolerant `-z` greps, so a rewrap cannot break it.

**The gate:** `build/round-1.gate.md` reads `GATE: PASS`, from `./check.sh --round --remote` at scope round, exit 0. The record holds no test count to quote.

## Notes
- NIT: tests/test_train.py:319: R8's equality with the commit is only tested for plain notes; an unchecked note in a train's report is not compared with its commit {tests S low}
