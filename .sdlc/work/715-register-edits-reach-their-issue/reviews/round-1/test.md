VERDICT: PASS

## Notes

- Gate: `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0, `Scope: round`). I ran no tests myself, and this change has no `checks.md`.
- **Requirement coverage.** Each Outcome bullet has a test that would fail on the old code:
  - **New title or kind.** `test_a_new_title_or_kind_reaches_the_issue` is parametrized over title and kind.
  - **No extra call when nothing changed.** `test_an_edit_keeping_title_and_kind_makes_no_extra_call`.
  - **Issues whose words aren't the register's.** `test_an_issue_someone_filed_keeps_its_words` covers the filer's issue, with the `Issue:` line kept or dropped and the record here or another machine's. `test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone` includes a planted marker. `test_a_change_s_issue_keeps_its_words` covers an issue a change holds.
  - **An edit back to an earlier value.** `test_an_edit_back_to_an_earlier_value_is_written` goes A, B, A, B over text, priority, theme and title, for ideas and nits.
  - **A stopped run rerun.** `test_a_stopped_return_to_an_earlier_value_reruns_once` stops after each of the 5 writes, with and without a lagging listing. It asserts the end state equals a clean run's and that no earlier write is sent twice.
  - **A `Set` back to an old value.** `test_a_set_back_to_an_old_value_is_no_rerun` pins that the run's own `set:` key isn't read as a stopped run resuming.
- **Edit to an existing test.** The `test_register_move.py` change is correct. A move that retitles an entry now retitles its issue too.
- **Evidence.** The round-1 evidence shows the new tests failing on the old code (10 failed, 6 passed) and then passing.
- **Not covered.** No test makes the title write itself fail, so the constraint "a failed title write is a failed run that a rerun finishes" rests on the stop-after-write test, which covers it indirectly. That's enough, so I'm not raising it.
