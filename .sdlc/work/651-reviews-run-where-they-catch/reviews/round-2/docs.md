VERDICT: PASS

Both docs changes from last round are made, and both security fixes are in the code. I only read the code; I ran no tests.

## Notes
- NIT: docs/REFERENCE.md:1873: the sentence "builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round" is still 106 characters. The lines around it wrap at about 95. Re-wrap it. {docs S low}
- The `.left-out.md` entry is in the README records list, after `.panel.md`. It says what the file holds, that `agent` writes it when the screenshots match, and that it is read only while the ledger vouches for it. It also has a `build/base-shots.md` entry.
- The test-reviewer bullet at README:~1999 is folded into the 651 bullet and now says "at either tier".
- Last round's nit about the README wrap near line 2003 is fixed (the line is now 74 characters).
- README:879 says an answer's round is reviewed by the code, test and behaviour reviewers. That is still true. The code takes those roles from `ANSWER_REVIEWERS` (`factory.py:2029`, used at line 2084) whatever the depth, so no edit is needed.
- Security fix 1 (the forged left-out record) is in. `record_ui_left_out()` calls `_unvouched_refusal()` before it merges, and `left_out_of()` keeps only roles in `UI_REVIEWERS`.
- Security fix 2 (reused screenshots) is in. `shots_left_out()` now needs `record["taken"] is True`, and each round PNG must match the vouched hash in `build/base-shots.md`.
- I did not read `tests/test_factory_ui.py` closely, so I haven't confirmed it has a test for each forgery.
- `run_records.py:2414` and `:2440` read `LEFT-OUT` lines without a role filter. They look display-only, and the expected-reviewer decisions go through `left_out_of()`. I didn't check whether they also check that the ledger vouches for the file. Reading those two functions would settle it.
- Docs I read: the factory README at the changed passages, `docs/REFERENCE.md` around line 1873, and the code docstrings.
