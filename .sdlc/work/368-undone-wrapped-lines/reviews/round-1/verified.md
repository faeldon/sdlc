- KEPT: test: C1: tests/test_land.py:3275: no test covers an `- UNDONE:` line wrapped in one pair of backticks, so removing the unwrapping in `read_proposals()` would go unnoticed; add a case asserting it reads the same as the bare line

## Notes

- The code itself is right: `read_proposals()` calls `factory.unwrapped()` and matches `UNDONE_RE` on the unwrapped line, including when the item has no continuation lines. Only the test is missing.
- This is new behaviour, since the old reader matched the raw line and a backticked item didn't read. The intent's Approach asks for it and the new docstring promises it.
- I checked by reading. None of the three new parametrized cases, the stop-at-next-item test or the `land-check` test starts an `- UNDONE:` line with a backtick. A grep of `tests/` for a backticked `- UNDONE:` line found none. The backtick tests that exist cover `- RECOVER:` only.
- I did not remove the call and rerun the tests, since I write nothing.
- I ran `git status`, `git diff`, greps and file reads, and read `build/round-1.gate.md`, which records a pass at round scope (`./round-check.sh`). I ran no tests and no `checks.md` command.
