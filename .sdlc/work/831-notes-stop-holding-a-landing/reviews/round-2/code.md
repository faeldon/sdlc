VERDICT: PASS

The kept change from round 1 is made. `_train_reading()` now records `mine["notes"] = commit_notes(tree, head)` where it first meets the change's landing commit and sets `pre`. That happens in every train, after any `_amend_patch` and whether the commit is new or already existed. `commit_notes()` reads `{shown, unchecked}` from the commit's own message, by the `UNCHECKED_HEAD` and `SHOWN_HEAD` constants that `land_message()` writes. The report and the commit cannot differ, so R8's "exactly as its landing commit carries them" holds. I did not run any test or the gate. I read the diff, the round-2 report and the new code.

**Failure scenarios**
- **Commit made before the train:** the commit step is skipped, but `pre` is still unset, so notes are read from the commit. The new test `test_the_loops_end_reports_the_notes_of_a_commit_made_before_it` covers this.
- **Note added to `decision.md` after the commit:** it is not reported, which matches the commit.
- **Amended commit:** the commit message is read after the amend, so the report follows the amended message.

## Notes
- NIT: plugins/factory/scripts/landing.py:633: `_decision_notes(folder, read)` leaves `read` untyped, while the functions around it are annotated. Use `read: Callable[[list[str]], list[str]]`. {style S low}
- NIT: plugins/factory/scripts/train.py:4208: `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it. Other helpers at this level are private (`_run_end`, `_wait_stop`), so `_unseen_notes()` would match them. (`commit_notes()` is called from `_train_reading()` alone, and `tests/test_land_question.py` calls it too, so it can stay public.) {style S low}
- Done well:
  - Reading the notes back from the commit message leaves one source of truth, with no parallel record to drift.
  - The headings are shared constants, so the writer and the reader cannot disagree.
  - The round-2 test reproduces the reviewer's scenario and was shown to fail against the old code.
