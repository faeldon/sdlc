DECISION: READY

**Why:** This change only writes docs. It adds the evaluation, sets the two `docs/FEATURES.md` markers to `keep`, and adds one paragraph each to `docs/REFERENCE.md` and `plugins/factory/README.md`. Both reviewers passed it in round 1 with nothing open above a minor nit. The gate passed, and the seven prose checks in `checks.md` failed when the build broke their targets and passed once restored. No spec was departed from, and `decisions.md` has no ledger lines.

## Open items
- None. The one docs nit (F1) is already dispositioned as minor and is not a finding to act on.

## Decisions to confirm
- None. There are no open ledger lines.

## What the person should see at the landing
- SHOWN: Whether Claude Code's worktree sweep reaches a change's worktree is written as unknown, not asserted. — The seed below depends on it, and only the person's run in `evaluation.md` (*The sweep*) settles it.
- SHOWN: Autopilot's record is stated in the factory README as two runs, $8.72 and $23.76, that opened seven changes and landed none. — The reader should see these figures, which match the intent's.
- SHOWN: The builder set the two markers with `sed -i ''` instead of Edit. — `git diff` showed exactly the two marker lines changed.

## A check only the person runs
- PERSON: Run the sweep check in `evaluation.md`, *The sweep*, to learn whether `cleanupPeriodDays` reaches a worktree made under `.claude/worktrees/` with `git worktree add`. — It settles the first seed below, and it is a Claude Code run on the person's machine.

## For the person at ship
Read `evaluation.md` first, in particular both verdicts and the *The sweep* and *The timer* sections. After that, read the two new paragraphs: **Beside `claude --worktree`** in `docs/REFERENCE.md`, and **Why autopilot runs here, not on a schedule** in `plugins/factory/README.md`. Check the two `(keep)` markers in `docs/FEATURES.md`. No published interface is touched.

- IMPACT: none — only prose and markers in docs, with no code change and nothing for a holder of the previous release to do differently.

## Each undone item's disposition
- UNDONE: [bug] A change's worktree may be removed by Claude Code's worktree sweep: `_add_worktree()` makes it under `.claude/worktrees/` with `git worktree add` and no `--lock`, where the sweep looks, and the docs don't say whether the sweep's limit to worktrees Claude made goes by a record or by the folder. A change proposed through a pull request (`[git] land = "pr"`) has a clean tree and its commits on the remote, so by the sweep's rule it holds no work once `cleanupPeriodDays` pass. Settle it first (the person's run in `evaluation.md`, *The sweep*); if the sweep reaches it, lock the worktree at `new` and `checkout` (`git worktree add --lock`, with a reason naming the change) and have close and drop unlock it before `git worktree remove`, if the sweep honours a lock, or else say in `docs/REFERENCE.md` to set `cleanupPeriodDays` past a pull request's longest wait. → seed: Settle whether Claude Code's sweep removes a change's worktree, then lock it or document `cleanupPeriodDays`
- UNDONE: [idea] `sdlc.py new`, `checkout` and the factory's `open-seed` never read `.worktreeinclude`, the file Claude Code copies named ignored files into a worktree from, so a host that has one must say the same again in `commands.worktree_setup`. Copy what a host's `.worktreeinclude` names into a change's worktree before `worktree_setup` runs, or name the file in `docs/REFERENCE.md`'s `commands.worktree_setup` so a host's setup can read it. → seed: Read `.worktreeinclude` when making a change's worktree, or name it in `commands.worktree_setup`'s docs
- UNDONE: [idea] Resume a begun autopilot run on a local timer: a loop whose process ends (its session closed, the machine restarted) waits for the person's `autopilot --run`, while its hours count on from `started`. `--run` needs no session and its lock refuses a second loop, so a desktop scheduled task or the machine's scheduler could run it; never `/schedule`, whose fresh clone holds none of the run's state. Worth building only once an autopilot run has landed a change (`evaluation.md`, *The timer*). → seed: Resume a begun autopilot run on a local timer once a run has landed a change
