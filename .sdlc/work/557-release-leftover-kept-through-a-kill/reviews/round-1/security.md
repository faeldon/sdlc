VERDICT: PASS

## Notes

There are no Critical, High, Medium or Low findings.

**Trust boundaries the diff touches**
- **The remote's `sdlc-release` branch:** anyone with push access can write to it, and release force-pushes over it.
- **Local state in the git common dir:** the release record and `refs/sdlc/proposed/sdlc-release`, which together decide whether a remote commit is release's own.

The risk to rule out was tampering: a stop leaving state that makes release accept, and overwrite, somebody else's commit.

**What I traced in `scripts/closing.py`**
- **Killed before the record:** the ref still names the leftover, and `_release_foreign()` reads the ref only when there is no record. The leftover is recognised and any other commit is refused.
- **Killed after the record, before or after the ref moves:** `pushed` names the leftover and `commit` the new commit. Only those two are accepted on the remote. `pushed` is `r.remote_branch`, which `_release_unready()` has already checked in the same run, so a foreign commit can't be recorded as release's own.
- **Killed after the push, before `pushed` is updated:** the remote's tip equals `commit`, so it is still recognised.
- **A push racing the run:** `_push_change()` is unchanged. Its lease still names the exact commit that was read, and it still refuses the base branch and any other branch name.
- **The ref can't be moved:** the run now stops before the push, with nothing on the remote changed.
- **The new commit is pruned before a rerun:** it has no ref until the ref moves. `_held_here()` then fails and the commit is made again, while `pushed` still names the leftover.
- **Switching to a local release after a stop:** `_leave_proposal()` keeps the ref on whichever of `pushed` and `commit` is on the remote, so ownership isn't widened.

**Input, secrets and dependencies**
- The new `update-ref` call takes an argument list, a constant ref name and a commit id from git or release's own record, so there is no shell or injection path.
- The new refusal prints only git's own error.
- The diff adds no dependency, secret, permission or network call.

**Done well**
- Moving the ref in one place, before the push, covers both a new commit and a rerun.
- `test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused` checks the security side at all four stops: the teammate's commit stays on the remote and no pull request opens.

**Already in the change's `notes.md`**
- `_release_question()` names the replaced leftover only when there is no record. I confirmed this in the code. It was so before this change, and only release's own commit can be replaced, so it is a gap in the question's wording, not a way to overwrite someone's work.

**What I ran**
- I read the diff, `intent.md`, the build report, the notes and the gate record. There is no `spec.md` or `decisions.md`, and `intent.md` says Tier 1.
- The gate's attempt 2 passed. Attempt 1 had 8,176 passed and one failure, an unused test fixture that has since been fixed.
- I ran the leftover and ref tests in `tests/test_release_pull_request.py`: 13 passed.
- My first read of the change folder exited 75 for want of a machine slot. The second try ran, so nothing this verdict rests on is missing.
