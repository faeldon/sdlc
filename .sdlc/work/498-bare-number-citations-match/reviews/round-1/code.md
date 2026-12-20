VERDICT: PASS

The fix is correct. `_judged()` now reads the reply through `_own_folder()` and then `_placeholders()`. That is the order the record is written in (`write_evidence_record`, evidence.py:1572), so a bare-number citation of the change's own folder now matches its recorded run.

## Notes
- The other places that compare a citation with a recorded call (`printed`, `_copied`, the `lookup`/`_cloned` path) all work from the already-converted `cited` list. They need no separate edit, which matches the builder's account.
- The *Paths (300)* docstring paragraph is updated to say the reply is read through `_own_folder()` then `_placeholders()`.
- I did not run the gate. Its record, `build/round-1.gate.md`, says PASS.
- The new test covers four citations that must pass: the bare number with `/build`, the full name, a bare `work/NNN` and the glob `work/NNN*`. It also covers two that must still be refused as never ran: another change's number and a different subpath.
- I ran `tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run`, and it passed.
- The builder reports reverting the fix and watching this test go red.
- This change adds no reader of agent-written text and no new refusal. The shapes it matches are the ones `_own_folder()` already handled in the record's writer.
