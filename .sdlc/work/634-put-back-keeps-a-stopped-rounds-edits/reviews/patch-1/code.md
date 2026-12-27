VERDICT: PASS

D2 is fixed. A rename's or copy's old path is now a left path of its own, so its staged deletion is never committed.

I read the diff and the builder's report. I ran no tests, and left the gate to the builder's recorded green run.

- **R4 and R9:** `_status_entries(olds=True)` lists the old path under the same code as the new one. `_amend_record(leave=…)` turns it on, and `_stray_paths()` turns it on too, so the two count the same paths. `_amend_record` already unstages `staged` paths that sit in `leave`, so the old path's staged `D` is unstaged before the amend. It stays in the worktree as an uncommitted deletion.
- **Other callers:** `olds` defaults to off, so every other reader sees status exactly as before. `_amend_record` without `leave` is unchanged.
- **Regression test:** `test_an_eject_never_commits_a_renamed_path_s_deletion` covers D2 end to end, with `git mv` in a stopped round followed by an eject. It checks:
  - that the stacked commit still holds `bb.txt`;
  - that HEAD matches the pre-train copy;
  - the exact worktree status (`D bb.txt` and `?? moved.txt`);
  - the `edits.paths` output.

  The builder reports that reverting either half makes it fail.

## Notes
- Done well: the flag is optional and defaults to the old behaviour, so the existing call sites were left alone. The test's assertions pin both the commit side and the worktree side.
- Ran: none. The builder's gate record is the suite's result.
- NIT: tests/test_train.py:2254: three stand-ins now have to mirror `_status_entries`'s signature by hand, so any later parameter will break them again. They could take `*args` instead. {tests S low}
