---
id: 753
slug: a-change-worktree-is-locked
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T01:38Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-3
depends_on:
serves: [O2]
origin: self
---

# 753 — A change's worktree is locked against a cleanup, and three small guards read what they should

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Four small gaps in robustness. None has bitten yet.

- **A cleanup could remove a change's worktree** (`2026-12-31-3`). Claude Code removes old worktrees it
  made once `cleanupPeriodDays` pass. Its docs don't say whether that can reach a change's worktree,
  which sits in the same folder, `.claude/worktrees/`. The one at risk is a change waiting on its pull
  request, clean and pushed, which looks finished. The docs do say the cleanup never releases a lock
  you set yourself, and nothing here sets one.
- **A damaged copy of the register can stop a close** (nit `2026-12-31-29`). The local copy of the
  register's GitHub issues is trusted once it holds a list. An issue in it with no `comments` raises a
  `KeyError`, which `closing.fix_trailers()` doesn't catch: it expects only a failed read.
- **A carriage return in a path is read as a newline** (nit `2026-12-31-33`). `factory._git_z()` says
  it reads paths as git printed them, but it reads them as text, so Python turns a `\r` into `\n`. Every
  reader of it then has the wrong path.
- **A train hashes `checks.md` twice as it begins** (nit `2026-12-31-35`). It records one hash as what
  the yes covered, then `checks_unshown()` hashes the file again to compare it with what the question
  showed. A file edited and put back between the two passes the comparison, while the train keeps the
  hash of the edited one and later runs those checks as approved.

## Outcome

- `git worktree list` shows a worktree made by `sdlc.py new` or `sdlc.py checkout` as locked, with a
  reason that names the change and says close or drop removes it. `git worktree remove` refuses it.
- Close and drop remove that worktree as they do today, through every way of landing. A worktree made
  before this change has no lock, and still closes.
- A lock someone else set is never released: close refuses there, as it does today.
- When git refuses the removal, over uncommitted work for example, the worktree is still there and
  still locked.
- A lock that can't be set never stops `new` or `checkout`: they say so and go on.
- `checkout`'s advice for a worktree whose folder is gone works on a locked one, which `git worktree
  prune` alone leaves alone.
- A damaged local copy of the register counts as no copy: a reader asks GitHub again, and a close
  finishes.
- `factory._git_z()` returns a path holding a `\r` with the `\r` in it.
- A train compares what the question showed with the hash it recorded, so the checks it later runs as
  approved are the ones the question showed.
- Each of these has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

Adds a lock to each change's worktree, and its release in the one step that removes it. Making
worktrees somewhere else would avoid the cleanup without a lock, but every host has the present path in
its `.gitignore`, and every reader looks there. The other three add no rule: one treats bad data as
missing, one reads bytes, and one drops a second reading.

## Affected

- **Area:** how a change's worktree is made and removed, the register's local copy, and two of the
  factory's readers.
- **Files & components:** `scripts/sdlc.py`, `scripts/closing.py`, `scripts/register_github.py`,
  `plugins/factory/scripts/factory.py`, `plugins/factory/scripts/train.py`, `docs/REFERENCE.md`, tests.
- **Downstream:** every host. Someone who removes a change's worktree by hand now has to unlock it
  first, and git's refusal shows them the reason.
- **Contracts:** close's steps are ones git refuses when something would be lost, and a rerun resumes
  where a failed step stopped.

## Constraints

- Removal is never forced, and never a double `--force` past a lock.
- A close stopped between the unlock and the removal is finished by a rerun.
- The factory's spike worktrees, which it makes and removes itself, don't change.
- No new config key.
- The lock works on every git the plugin works on today, so it uses no newer option of `git worktree
  add`.

## Open questions

- Does Claude Code's cleanup reach a change's worktree at all? Its docs don't say, and only waiting out
  its period would show it. The lock is worth its few lines either way.

## Approach

Nits taken in: 2026-12-31-29, 2026-12-31-33, 2026-12-31-35.

**The lock.** Once `_add_worktree()` has made the worktree, it locks it with a `git worktree lock
--reason` of its own, the reason opening with a fixed prefix kept in one constant. A failure to lock is
printed and stops nothing. `_make_checkout()` also takes up a worktree left standing by a failing
`post-checkout` hook: lock that one too. `closing._step_remove_worktree()`, which every landing and drop
goes through, reads the worktree's lock from `git worktree list --porcelain`. It unlocks only a reason
with that prefix, then removes. If git refuses the removal, it locks the worktree again with the same
reason and gives git's refusal. `_checked_out()`'s message names the unlock before the prune.
`docs/REFERENCE.md`, *`.sdlc/work/` and worktrees*, says the worktree is locked, why, and how to remove
one by hand.

**The register's copy.** `register_github.cached()` keeps `holders` only when each is a mapping with a
list of mappings as its `comments`. Otherwise it leaves `holders` out, so `_holders()`, `entries_of()`
and `status_line()` all take their present path for no copy.

**The path.** `_git_call()` reads a `z` listing as bytes and decodes them as UTF-8, with no newline
translation. A `text` reading doesn't change. If `sdlc.py`'s own NUL-separated readers have the same
fault, that is a finding, not part of this change.

**The hash.** `checks_unshown()` is given the hash the train's entry recorded, and compares that. It no
longer hashes the file for a person's yes. A batch that approves itself keeps its own rule.
