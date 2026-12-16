VERDICT: PASS

I mapped each outcome in the intent to a test. I ran no tests myself, because the gate's record already covers the suite.

## Notes
- Outcome 1 (ignored paths are left out before `commit`, `stack` and the record's amend): `test_a_landing_leaves_out_what_the_base_ignores` covers all three.
  - The test sets up an untracked `gen/out/big.bin` under a `gen/` line the base added after the branch point.
  - Without the change, `land` would refuse the file as unsnapshotted and `stack` would refuse it as a stray, so the test can fail.
  - `land` is asserted to commit with nothing under `gen/` staged, and the file is asserted to still be on disk.
  - `stack` is asserted to succeed with nothing under `gen/` in the amended commit.
- Outcome 2 (a path the base doesn't ignore is refused as today): the test covers this. `tool.lock` still refuses `land`, and `keep.bin` still refuses `stack`, with the same wording and no amend.
- Constraint "a tracked file stays a tracked edit": `gen/kept.txt` is tracked under the ignored folder, and editing it still refuses at `stack`.
- Constraint "rules come from the base's tree, never the worktree": the branch's `.gitignore` predates the base's line, so a pass here shows the base's rules were the ones read. No test shows that a line the branch adds to its own `.gitignore` is not honoured.
- Gate: `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, with exit 0 on attempt 1. I read only its head, so I did not check its test count.
- `tests/test_modules.py` pins the new `GIT_DIR` and `GIT_WORK_TREE` override, so the git-env invariants hold.
- `checks.md`: the change has none, and none is needed. The test is a normal suite test and fails without the change on its own, not only by reverting a file move.
- NIT: tests/test_land.py: no case for a nested `.gitignore` in the base, or for the base being unreadable, which should fall back to refusing. The plan decided that nested files count and the fallback is in the code, but neither is pinned. {tests S low}
- NIT: tests/test_land.py: the branch's own `.gitignore` line is never tried as an exemption. A small second case would pin the "a change can't widen its own exemption" constraint. {tests S low}
