- KEPT: test: C1: tests/test_land.py: no test asserts the `−` line, `0 gone`, or that two copies of an item count as two. The only test of `changed` adds one note.
- KEPT: test: C2: tests/test_land.py: `read_shown` does check each entry's `asked` and `lines`, but `test_a_broken_shown_record_is_a_warning_never_a_refusal` only feeds it bad top-level shapes. Nothing pins an entry that is missing `lines`.
- KEPT: docs: C3: AGENTS.md: `land-check --asking` writes the land-shown record before the WAIT, and neither the "Writes before a WAIT" paragraph nor the line-344 "read-only reading" wording covers it. The diff's only AGENTS.md edit is the `preview` rename.

## Notes
I read `landing.py` (`read_shown` and the start of `shown_changes`), the `test_land.py` tests on the shown record, and the AGENTS.md diff. I ran no tests, since the gaps showed from reading alone. For C2 I judged the code correct and the gap to be test coverage only.
