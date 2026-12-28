VERDICT: PASS

The patch is covered by tests that can fail. The gate record (`build/patch-1.gate.md`) is green: `./check.sh --round --remote`, Exit 0.

- The builder's evidence record (`build/patch-1.evidence.md`) matches the report. Before the fix the three new tests failed on their assertions, and after it `test_remote_gate.py` passed with 136 tests. With the removal skipped, both planted-file cases failed again.
- `test_a_planted_impact_file_never_reaches_the_runner` covers both ways the carry can come up empty: no usable map, and a failed carry. For each it plants an untracked file at `IMPACT_PATH` and asserts two things: the pushed tree lacks the file, and the worktree's copy is still there. Removing the `update-index --force-remove` call fails it, so it can fail.
- `test_the_impact_path_is_ignored` checks that `.gitignore` lists the path. It is a one-line static check, and I didn't ask for it as a `checks.md` section.
- No test makes the removal itself fail, so the new `Fallback` branch has no test.

## Notes
- NIT: tests/test_remote_gate.py:931: no test makes `update-index --force-remove` fail, so the new `Fallback` branch (exit 75) is untested {tests S low}
- I ran no tests of my own and used the gate record and the builder's evidence. `checks.md` has no new section to review for this round.
