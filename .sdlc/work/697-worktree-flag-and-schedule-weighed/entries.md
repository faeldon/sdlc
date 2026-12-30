# 697-worktree-flag-and-schedule-weighed — entries

## [2026-12-31-3] [idea] Settle whether Claude Code's sweep removes a change's worktree, then lock it or document `cleanupPeriodDays`

Left undone by 697-worktree-flag-and-schedule-weighed, carried forward when it landed: [bug] A change's worktree may be removed by Claude Code's worktree sweep: `_add_worktree()` makes it under `.claude/worktrees/` with `git worktree add` and no `--lock`, where the sweep looks, and the docs don't say whether the sweep's limit to worktrees Claude made goes by a record or by the folder. A change proposed through a pull request (`[git] land = "pr"`) has a clean tree and its commits on the remote, so by the sweep's rule it holds no work once `cleanupPeriodDays` pass. Settle it first (the person's run in `evaluation.md`, *The sweep*); if the sweep reaches it, lock the worktree at `new` and `checkout` (`git worktree add --lock`, with a reason naming the change) and have close and drop unlock it before `git worktree remove`, if the sweep honours a lock, or else say in `docs/REFERENCE.md` to set `cleanupPeriodDays` past a pull request's longest wait.
See .sdlc/work/697-worktree-flag-and-schedule-weighed/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-4] [idea] Read `.worktreeinclude` when making a change's worktree, or name it in `commands.worktree_setup`'s docs

Left undone by 697-worktree-flag-and-schedule-weighed, carried forward when it landed: [idea] `sdlc.py new`, `checkout` and the factory's `open-seed` never read `.worktreeinclude`, the file Claude Code copies named ignored files into a worktree from, so a host that has one must say the same again in `commands.worktree_setup`. Copy what a host's `.worktreeinclude` names into a change's worktree before `worktree_setup` runs, or name the file in `docs/REFERENCE.md`'s `commands.worktree_setup` so a host's setup can read it.
See .sdlc/work/697-worktree-flag-and-schedule-weighed/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-5] [idea] Resume a begun autopilot run on a local timer once a run has landed a change

Left undone by 697-worktree-flag-and-schedule-weighed, carried forward when it landed: [idea] Resume a begun autopilot run on a local timer: a loop whose process ends (its session closed, the machine restarted) waits for the person's `autopilot --run`, while its hours count on from `started`. `--run` needs no session and its lock refuses a second loop, so a desktop scheduled task or the machine's scheduler could run it; never `/schedule`, whose fresh clone holds none of the run's state. Worth building only once an autopilot run has landed a change (`evaluation.md`, *The timer*).
See .sdlc/work/697-worktree-flag-and-schedule-weighed/notes.md in its commit.
Raised 2026-12-31.
