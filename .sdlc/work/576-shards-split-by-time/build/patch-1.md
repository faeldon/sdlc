I built nothing in this patch round: the code the fix applies to isn't in this worktree, and I can't bring it in without git. The tree is unchanged.

The reviewer read line 333 in the tree the landing train built, which has 572 stacked under 576 (`BASE-TREE: ef440e97…`). That tree's `shard()` reads `Failed:` ids from the scratch commit's message. This worktree's branch is older than 572: it has no `failed_ids()`, `pytest_args()`, `head_message()`, `IDS_ENV` or `ids` parameter. 572 is on the base branch now, at `tests/remote_gate.py:214`.

The fix itself is small. In the stacked `shard()`, print the `remote-gate-time` lines only when `ids` is empty. Then add one test: a scratch root whose `HEAD` message holds a `Failed:` line prints no time lines, and the same run without it still prints them.

I could only build that here by copying 572's bisect code into 576's branch. That would duplicate another change's diff and conflict with it at the landing. Bringing the branch up to its base is the factory's write, not mine, so it needs your answer.

The earlier evidence failed for a reason other than the finding. The bare `grep` in this shell exits 0 even when nothing matches, probably a wrapper from the shell profile. With `/usr/bin/grep`, the worktree read exits 1 (no match) and the base checkout's read finds line 214.

- DECISION: [blocking: scope] Bring 576's branch up to the base branch (which now holds 572) before this patch is built? Recommend bringing it up to the base branch.
  - OPTION: bring 576 up to the base branch, then resume me — the fix and its test are written against the code they change, and the gate checks them there; one extra step before the patch
  - OPTION: leave the branch as is and let the train's resolver add `if not ids` when it stacks 576 on 572 — no rebuild here; the fix goes in with no test, and the review found exactly that gap
  - OPTION: drop the change from this patch round — nothing to do now; a bisect run can still overwrite a slow file's kept time with a fraction of it, until a full run measures it again
  - WHY: the review asked for a tested fix, and the test can only be written where `ids` exists

## Evidence

```
$ ! /usr/bin/grep -n "def failed_ids" <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests/remote_gate.py
$ /usr/bin/grep -n "def failed_ids" <path-to-clone>/tests/remote_gate.py
```
