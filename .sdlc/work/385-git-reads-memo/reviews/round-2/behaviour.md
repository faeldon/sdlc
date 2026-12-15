VERDICT: PASS

The rework only changed `tests/test_git_reads.py`, and the new tests do what the kept changes asked for. All 9 tests in the file pass. In a scratch copy, removing any one of the four after-child forgets (`_run_group`, `run_probe`, `_serve`, `shots`) made a test fail.

## Notes

**What I checked this round**
- The file hashes in `build/round-1.files` and `build/round-2.files` differ only for `tests/test_git_reads.py`, so the scripts are the ones round 1 ran end to end. I didn't repeat the base-against-change command comparison or the step-memo timing.
- The gate record `build/round-2.gate.md` is green (exit 0, `Scope: round`, 707 s). It is the suite's result for this round.
- The R2 behaviour test covers `_run_group()` and `run_probe()`. `_serve` and `shots` are covered by the AST rules, which the kept change allowed.
- I read the new R6 test for a step that raises, and it passes. I didn't move the restore out of `finally` to see it fail.
- The mutation script is `mutate.py` in my scratch directory. It copies the worktree without `.git` or `.sdlc`, replaces one forget at a time with `pass`, and runs the memo tests in the copy.

**checks.md**
- `## The measurements are recorded`: I expect exit 0 with the tree unchanged. The `## Measurements` section of `notes.md` has all three lines (`git processes`, `wall`, `test_the_step_memos_change_no_step`), each with a before and an after figure in the shape the `grep` patterns ask for. I did not run it.

**A command that didn't run**
- One of my shell commands had a placeholder that zsh rejected with a parse error, so it ran nothing. No finding rests on it.

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider tests/test_git_reads.py
$ cd <path-to-clone> && uv run --group dev python <tmp>/tmp.ukYx0W3w1B/mutate.py "$PWD" <tmp>/tmp.ukYx0W3w1B/second
