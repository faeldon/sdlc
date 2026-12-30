VERDICT: PASS

## Notes

- This change only deletes branches no input can reach, and the diff matches the intent. It removes the `_standings()` skip, the quoted-title fallback in `waits`, the id-less name in the `--all` waiting row and the `_free_and_held()` fallback key. It leaves `_next_themes()`'s `rank` guard alone. The only `"id": None` in `scripts/` is the `nits` theme line (`sdlc.py:13257`), and `_free_and_held()` filters that line out of `rows`. I did not re-trace the builder's chain from `inbox_entries()` through `parse_entries()`. I judged it consistent with the diff.
- The gate record `round-1.gate.md` is `GATE: PASS` with `Scope: round`. The builder's report says an earlier full remote check was red on `test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`, a timing test this diff doesn't touch. It says that test passed when rerun locally by name. I did not rerun it or check the report against the evidence record.
- No test was added, as the intent's Approach says. Output stays pinned by the existing next-up and status tests (the builder reports 73 passed).
- No new comments were added. The edits only trimmed wording in a comment and two docstrings.
- The report names each guard's callers and the entry source checked, as the Approach asked.
- I ran no tests or commands beyond reading the diff and the build records.
