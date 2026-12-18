
Settled from the code:
- **How the child says so.** It prints one exact line on stderr carrying a token the parent made. The parent reads stderr on the thread holding the lock and drains stdout on another thread. I chose this over a polled file because the line is no new state in the git common dir, can't go stale, and works the same on Windows (*Alternatives rejected*).
- **Whether `_step_tell_issues` runs after the release.** It does, and already does on the path without a handoff. `_run_close_steps()` calls `hold.close()` and then `_step_tell_issues(c)` (lines 1410–1412), and its comment says the tracker's calls "are no part of the span it guards". The child signals at that same point, so the issues are told after the release in the handoff path too.
- **Nits.** None were offered on these paths and none are taken in, so the Requirements section has no `Nits taken in:` line.

Left for you:
- **Should another close be able to merge once the lock is free, when no `land_deploy` is set?** The spec follows your Outcome: the lock goes at the `Close` commit, so another close may merge while this child removes its worktree and pushes, as a host's close already allows.
  - If you agree, R2, R4 and R9 stand as written. The second close's push would include the first close's commits, and a push that one of them fails is `push_failed`, never a failed close. With a deploy set, `_open_deploys()` still refuses the second merge until the deploy has run.
  - If you'd rather the child keep the lock through its push, the release point moves from after `remove folder` to after `_step_push()`. R2 and R9 change to match. File commits and `new` would still wait out the push, but not the deploy or the cleanup.
