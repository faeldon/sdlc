---
id: 535
slug: checkout-from-remote
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T13:24Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-22-14
depends_on:
serves: [O3]
origin: self
---

# 535 — A change in review can be picked up on another machine from its remote branch

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Only `sdlc.py new --worktree` (`cmd_new()` in `scripts/sdlc.py`) makes a change's worktree, at
`.claude/worktrees/NNN-slug`, on the machine that opened the change. Every later step (ship, close,
the factory's build and land) finds the change by that worktree and its folder under `work_rel()`.
In PR mode (527-land-through-a-pull-request, `[git] land = "pr"`), the change's branch, its copy
on the remote and its pull request are the change: a teammate can review it on GitHub, or the
person can be on another machine, but neither has a worktree to continue it from. Today they must
make one by hand (`git worktree add`), get the path and the branch name right, remember the repo's
`commands.worktree_setup`, and hope the local branch they made matches the remote's. A worktree
made that way has no `.sdlc/last-id` and none of what `new` writes, and nothing checks that the
branch holds the change it is named for.

## Outcome

- `sdlc.py checkout NNN` fetches `NNN-slug` from the remote, makes the worktree at
  `.claude/worktrees/NNN-slug` on a local branch of that name tracking the remote's, and runs the
  repo's `commands.worktree_setup` on it, as `/sdlc:intent`'s Step 5 does after `new`.
- It refuses, writing nothing, when the remote has no such branch, when the branch's change folder
  isn't the change named (a different number or slug, or no folder), when a worktree for the change
  already exists, and when a local branch of that name exists and differs from the remote's.
- After it, `status`, `/sdlc:ship`, `/sdlc:close` and the factory's commands find the change as
  they would one made by `new`, and a PR-mode close refreshes or finishes its pull request from
  this machine. A test proves each on a scratch repo with a bare remote: a checkout, then a close
  that proposes and one that finishes.
- Numbering is untouched: `checkout` claims no number and never moves the local counter backwards.
- A command named in the skills, so a person can run it from a session: which skill offers it is
  the spec's call.
- **Moves O3:** continuing a change on another machine, or a teammate's, is one command, not a
  hand-made worktree that the plugin can't vouch for.

## Adds or removes

It adds one subcommand, `checkout`, and the refusals that keep its worktree trustworthy. Nothing
underneath would do it instead: git can make a worktree, but not check that the branch holds the
change, set up the repo's ignored tools, or keep the counter right.

## Affected

- **Area:** making a change's worktree; the paths every reader of a change depends on.
- **Files & components:** `scripts/sdlc.py` (a new `cmd_checkout()` beside `cmd_new()`, the argparse
  table, `change_dirs()` and `checkout_of()` read only, `READ_ONLY`/`ALLOW_RULES` if it belongs in
  either); `skills/` (whichever skill names it); `docs/REFERENCE.md` (*`.sdlc/work/` and worktrees*
  and *Landing through a pull request*); `docs/FEATURES.md` (the command map);
  `tests/test_adoption.py` or a new test file.
- **Downstream:** teams with `[git] land = "pr"`; a person on a second machine; the factory, which
  reads worktrees by path; `retro`'s surface, built from `COMMANDS`.
- **Contracts:** every path to the folder built from `work_rel()`; never `main` in a git call;
  `trunk_refusal()` before a write; numbering (`ids_mode()`, `claim()`, `.sdlc/last-id`), which a
  checkout must never claim or move back; the scripts run on Windows; `worktree_setup` is the only
  host command a worktree's making runs.

## Constraints

- `checkout` never pushes, never forces, never resets a local branch, and never writes the main
  checkout's tree.
- A change made by `new` on this machine behaves exactly as today.
- The existing new, close, adoption and numbering tests pass unchanged.

## Open questions

- ~~Does `checkout` work in local mode too (a branch pushed by hand), or only with `land = "pr"`?~~
  Resolved: both; the branch shows whether it was proposed, and `[git] land` isn't read (spec 21).
- ~~Which skill offers it: a new `/sdlc:checkout`, a line in `/sdlc:status` for a remote branch with
  no worktree, or both?~~ Resolved: no new skill; `status` prints `■ On the remote` with the
  command (spec 23).
- ~~What does the new worktree's `.sdlc/last-id` hold: the higher of the local counter and the
  branch's own, as a stack settles it?~~ Resolved: the branch's own, raised to the change's number
  only when missing or lower (spec 19).
