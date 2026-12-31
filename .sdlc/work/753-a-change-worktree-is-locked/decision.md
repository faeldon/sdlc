DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the round-2 gate (`./check.sh --round --remote`) is green. The one change kept after round 1 was a damaged register copy that could still crash the readers. Round 2 closed it with six new cases that failed on round 1's code. Both open defaults are ones the build follows, so the person's yes at the landing is enough.

**Open items:** none.

**Decisions to confirm:**
- CONFIRM: D1: The build checks each holder's `number` and `labels`, and `comments` too, which is wider than the intent's Approach (`comments` only). The builder showed `{"number": 1}` still crashing on `KeyError: 'labels'` otherwise, and round 2 widened the check further. It is a scope call, so the person weighs it, and a yes at the landing is enough.
- CONFIRM: D2: A batch that approves itself (`--by auto`) now also uses the recorded hash to tell whether the change has checks. The `accept_due()` rule is unchanged. It is a small policy reading of "keeps its own rule", so I leave it to the person's yes rather than settle it.

**What the person should see at the landing:**
- SHOWN: D3 (a finding, not a blocking decision) — `sdlc.py`'s own NUL-separated readers (`_git_paths()`, and the `-z` reads near lines 4970, 7850, 8273 and 8825–8867) read in text mode and have the same `\r` fault. The intent put this out of scope, so it is for a later change.
- SHOWN: The lock is `git worktree lock --reason`, set on worktrees made by `new` and `checkout`. A person removing one by hand must now unlock it first, and `docs/REFERENCE.md` says so.

**For the person at ship:** Look first at `closing._step_remove_worktree()`, which reads the lock, unlocks only a reason with the plugin's prefix, removes the worktree, and re-locks it if git refuses. Then look at `register_github._whole()` and `_comment_whole()`, `factory._git_call()`'s byte-decoded `z` reading, and `checks_unshown()` in `train.py`. No published interface is touched beyond what the intent's Affected section names.

- IMPACT: patch — Worktrees are now locked and the three guards are hardened. Nothing anyone receives changes, except that removing a change's worktree by hand needs an unlock first.

`notes.md` does not exist, so there are no undone items to dispose of.
