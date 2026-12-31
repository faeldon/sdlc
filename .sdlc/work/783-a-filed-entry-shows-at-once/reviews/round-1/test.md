VERDICT: PASS

I read the diff and the gate record. I ran no tests myself.

## Notes
- **Gate:** `build/round-1.gate.md` says `Verdict: PASS`, `Scope: round`, exit 0, and the full gate ended "Validation passed". The builder's evidence covers the 424-test run of `tests/test_register_github.py` plus `tests/test_modules.py`.
- **Filed entry shows at once:** `test_a_filed_entry_is_read_at_once` covers an idea, a nit on an existing theme's issue and a nit on a new issue. Each is checked through `inbox_entries()` and `read()`, with `FAKE_GH_LAG` on.
- **A second `fresh()` inside the window:** the same filing test and the edit and retire tests each call `fresh()` again and assert the new state is still there.
- **Edit, retire, adopt and give-back:** each has its own test. Retag goes through the same `_Run.once()` path as an edit, so it is covered with them. The give-back test runs without the lag.
- **Unreadable issue:** `test_an_issue_that_can_t_be_read_keeps_the_listing` uses the new `FAKE_GH_FAIL=view`. It asserts the write is done and the copy keeps the list's text.
- **Failed list read:** `test_a_failed_read_keeps_what_was_written` covers `wrote` surviving it.
- **Nothing written lately:** `test_nothing_written_lately_reads_no_issue` covers no `wrote`, an old one, a damaged one and a damaged time. It counts direct reads from the fake's call log, and `_views` is 0.
- **Extra cases:** the posts test covers notes read directly and a stranger's verdict issue staying out of the copy. The opened-issue test covers a filing stopped after its issue opened.
- **Mutation checks:** the builder reports breaking each recording site, and the checks on age, digits and labels, and seeing a test fail each time. I didn't rerun them, but they fit the tests' assertions.
- **No `checks.md`:** none is needed, because every requirement has a suite test that would fail without the change.
- **Reader of an agent's reply:** none is added.
- NIT: tests/test_register_github.py:2562: the 737 test now stubs the private `_wrote` to {}, so it no longer shows that a clean write adds no direct read outside the new `wrote` path. Counting the reads and asserting exactly the `wrote` ones would keep the old guard. {tests S low}
