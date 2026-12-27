VERDICT: PASS

Both changes have a test that fails without them. The gate record (`build/round-1.gate.md`) is `GATE: PASS`, `Scope: round`, exit 0. It quotes no failing test, and I didn't run the gate again.

## Notes

- **Newest notes.** `tests/test_register_github.py::test_an_entrys_newest_notes_are_read` gives one entry an older and a newer notes comment from a trusted member. It adds an even newer notes comment from an outsider (association `NONE`). It asserts `notes_of()` returns `"New notes.\n"`.
  - The old `setdefault` would return `"Old notes.\n"`, so it fails without the change.
  - The outsider comment covers the constraint that only a trusted member's notes count.
  - The rerun check is still covered by the existing `test_stopped_notes_are_posted_over_older_ones`, which this change doesn't touch.
- **Ready-at-begin.** `tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin` calls `_join_refusal({"order": []}, ready, [], "001")` on a state with no `ready_at_begin`.
  - It asserts the check's own answer: `why is None` and the ready change is returned.
  - Without the parentheses, `name in None` raises `TypeError`, so the test fails.
  - The test builds a real ready worktree and mocks nothing between the change's own functions.
- **Run record.** Per the builder's record, both new tests failed when the fix was reverted and passed when it was restored. I read that record and ran no tests myself.
- **No `checks.md`.** The change has none, and none is needed. Both requirements are behaviour tests, not file or key moves.
- **Reader of agent-written text.** The change doesn't add or narrow one. It only changes which comment `view()` keeps.
