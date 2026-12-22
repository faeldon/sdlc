DECISION: ESCALATE

**Why:** All four kept changes are done, round 2 passed with every reviewer and the round gate is green. One path the code reviewer raised from reading only still holds when I trace it: a change checked out on a second machine and dropped there can be recorded as a `Drop` after it has merged. No test covers that order.

**Open items**
- No unresolved CHANGE.
- code (round 2, optional, not reproduced): drop on the second machine, then the first machine refreshes the pull request and it merges, then the second machine closes the drop. This is the look below.
- The remaining reviewer nits are recorded as minor in `findings.md`. There is no `notes.md`, so there is nothing to dispose of.

**Decisions to confirm**
- SETTLED: D2: `_undroppable()` already states the rule ("merged or unreadable is a refusal, never a guess"). This change applies it to the link-only entry it creates, `plan.md`'s R11 tests cover `drop` as well as close, and `test_a_dropped_change_s_close_that_can_t_read_it_refuses` asserts the refusal.

**Other reasons to escalate**
- ESCALATED: look: `scripts/closing.py: _read_proposal()` and `_close_dropped()` — a landed change can be recorded as dropped. Accept it as built, file it, or send it back for a fix with a test.
  - RISK: medium: a checkout's entry has a `url` and no `number`, so `_read_proposal()` discards a merged answer whose head differs from `pushed`. `said` is then None, the withdraw finds no open pull request and skips the re-read, and close goes on to record `Drop`, archive the change as not planned and delete its local branch.

The code reading behind that look:
- **Order needed:** the drop happens on the second machine while the pull request is open. The first machine then refreshes it, it merges, and the second machine runs close.
- **Why the builder's fix misses it:** the fix for a merged change was made in `_undroppable()`, which covers only a drop made after the merge.
- **What limits the damage:** the merged commits stay on the remote base branch.
- **Spec limit it breaks:** the spec says that once one machine refreshes the change, the other's close refuses. On this path it doesn't.

**What the person should see at the landing**
- SHOWN: for a branch pushed by hand under `land = "pr"`, `checkout` now prints a `git push --force-with-lease` command that deletes the remote branch, for the person to run — the spec asked only for a warning. The command is never run for them, its lease names the checked-out commit, and the local branch holds everything it removes.
- SHOWN: `_write_state()` now removes the temp path and creates it new — this shared function also serves `new` and other callers, and the change closes a symlink overwrite found in round 1.
- PERSON: on a real repo with `land = "pr"`, propose a change, clone elsewhere, run `sdlc.py checkout NNN` and then `/sdlc:close NNN`; it should name the same pull request and ask its question. You run this (spec, *Verification*).

**For the person at ship**
- Look first at `_read_proposal()` and `_close_dropped()` in `scripts/closing.py`, then `adopt_proposal()` and `proposed_entry()`.
- `PROPOSALS` is now written by `checkout` as well as close. You approved this in the spec's *Contracts touched*.
- The new `checkout` command and its `worktree_setup` run from the base branch's config are also as the spec describes them.
- `tests/test_modules.py` gains three names, as you decided in D1.
- IMPACT: minor — someone can now check a change out on another machine with `sdlc.py checkout`, and `status` lists the changes only the remote has.
