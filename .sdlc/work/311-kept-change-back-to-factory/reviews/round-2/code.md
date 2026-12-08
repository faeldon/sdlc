VERDICT: CHANGES

D2 is built and the R7 test covers it. The new amend can, however, carry staged files into the landing commit.

- CHANGE: [contract] plugins/factory/scripts/landing.py:2264: `_relanded_by_person()` runs `git commit --amend -F -` before `_amend_record()` has refused anything dirty outside the change's folder, and a plain amend commits whatever is in the index. A file staged in the change's worktree after its gate and review would go into the landing commit, `_amend_record()` would then find it clean, and close would put it on the base branch ungated and unreviewed, under `by=person`. Add `--only` to this amend, which with `--amend` and no paths rewrites just the message, so `_amend_record()` still refuses the stray file. Add a test that stages a file outside the folder before `land --close` of a relanded change and asserts that close refuses and `HEAD` doesn't hold the file.

## Notes

- NIT: [correctness] plugins/factory/scripts/landing.py:2199: if `_say_fixed()` fails, or the process dies after `_amend_record()`, a rerun of `land-fix --commit` finds nothing changed and never reaches `_say_fixed()`. It then refuses as "the builder changed nothing", so the paragraph can't be added on a retry {robustness S low}
- NIT: [correctness] tests/test_land.py:5262: R6's "second conflict" case greps one source line of `cmd_resolve()` rather than driving the stop, so rewrapping that string breaks the test, and an unreachable message would still pass it {tests M low}

**Done well:**
- `relanded` is recorded at `train --begin`, so a change that the person's own train commits is never rewritten.
- The rewrite changes only the `by=` value, and a rerun finds nothing to do.
- The R7 test now starts with a self-approved train, which is the case D2 answers.

**What I ran:** no tests. The finding rests on how `git commit --amend` treats the index, which I checked against `git help commit` for `--only` (git 2.56.0), and on reading `cmd_land_close()` and the train's `close` step, neither of which checks for a dirty tree first. I did not reproduce it. Round 2's gate record is `GATE: PASS` (`./check.sh`, exit 0).
