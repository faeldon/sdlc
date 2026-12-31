VERDICT: PASS

## Notes
- `checks.md` does not exist for this change. It is Tier 1, so there was nothing to read or run.
- The spec names no end-to-end path beyond the Outcome list. I ran the closest one, `sdlc.py new --worktree`, in a scratch repo.
- The run-through only partly covered the close and drop outcomes. I did not run a real `close` or `drop` through the shell. `tests/test_worktree_lock.py` (11 tests) covers unlock-then-remove, re-locking after a refused removal, and refusing a lock someone else set. The factory's `_git_z`, train hash and `cached()` tests also passed. The build's gate record (`round-1.gate.md`) is PASS, and I did not rerun the gate.
- My reading of the diff is that `_step_remove_worktree` leaves a worktree with no lock to a plain `git worktree remove`, so an older worktree still closes. A lock whose reason doesn't open with `sdlc change` is not unlocked, and git's refusal is returned. I did not run either case by hand.
- The spec's open question, whether Claude Code's cleanup reaches a change's worktree, can't be tested here.

## Evidence
- **New worktree locks:** in a scratch git repo I ran `sdlc.py new demo --worktree`. `git worktree list --porcelain` showed `locked sdlc change 001-demo: /sdlc:close or /sdlc:drop removes it`. That is a reason naming the change and saying close or drop removes it.
- **Removal is refused:** `git worktree remove .claude/worktrees/001-demo` failed with "cannot remove a locked working tree, lock reason: sdlc change 001-demo: …".
- **Tests:** `tests/test_worktree_lock.py` passed 11 of 11. A selected subset of `test_git_reads`, `test_register_github` and `test_train_loop` passed 292 of 292.
- **Diff:** I read the diff of `sdlc.py` and `closing.py`.
  - `lock_worktree()` prints a warning and continues when the lock fails.
  - `_make_checkout()` also locks a worktree taken up after a failed `post-checkout` hook.
  - `_checked_out()`'s message now names `git worktree unlock` before `prune`.
  - Removal is never forced.
