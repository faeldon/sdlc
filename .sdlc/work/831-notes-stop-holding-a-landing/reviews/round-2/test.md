VERDICT: PASS

The kept change is made. `landing.py:3718` no longer records the train's notes from `decision.md` when the commit step runs. `_train_reading()` now records `mine["notes"] = commit_notes(tree, head)` where it first meets the change's landing commit, and sets `pre` there. That covers a commit made in this train, one made before it (a put-back, or a crash between commit and record), and an amended one, since `_amend_patch` runs first. `commit_notes()` reads the two headings from the commit message, using the `NOTES_HEADS` constants that `land_message()` writes from. The report and the commit can't differ.

I read the gate's record (`build/round-2.gate.md`): `GATE: PASS`, `Scope: round`, exit 0. I ran the new and related train tests, named, in the foreground: `pytest tests/test_train.py -k "notes or commit_made"` gave 3 passed.

Test coverage of the fixed scenario:
- **Put-back case:** `test_the_loops_end_reports_the_notes_of_a_commit_made_before_it` commits the change `by=auto` before the train. It then adds a later note to `decision.md`, asserts the train ran no `commit` step, and asserts `notes` equals the commit's paragraphs without the later note. This is the supervisor's scenario, and it would fail on the old code.
- **R8 `by` cases:** `test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw`, parametrized over `auto` and `person`, still covers them.
- **Commit-message reader:** `test_shown_notes_are_asked_shown_and_committed` now also checks that `commit_notes` reads both headings back from the commit.

## Notes
- NIT: tests/test_train.py:319: R8's equality with the commit is only tested for plain notes; an unchecked note in a train's report is not compared with its commit {tests S low}
- Well covered: R8's `auto` and `person` loop-end cases, and the reading of a commit made before the train.
- The checks in `checks.md` are unchanged by this rework, and I did not run them.
