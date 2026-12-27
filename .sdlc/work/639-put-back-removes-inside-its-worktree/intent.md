---
id: 639
slug: put-back-removes-inside-its-worktree
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T14:57Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-30
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-27-30]
---

# 639 — A put-back removes a left path only inside its worktree, and says why when it can't

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a landing train puts a change back, `train.py`'s `_clear()` and `_give_back()` (634) remove
each left path that the commit they return to lacks with `(tree / p).unlink(missing_ok=True)`
(bug 2026-12-27-30, found by 634's security review). Two things go wrong there:

- `tree / p` is followed through any symlinked parent, so a round that left `a` as a symlink to a
  directory outside the worktree and `a/b` as a left path makes the put-back delete `b` outside the
  worktree. The reviewer rated it low: a builder able to set that up can already run any command.
- A left path that has become a directory raises `IsADirectoryError` (or `PermissionError` on
  macOS) out of `unlink`, so `--eject` and `--stop` end in a traceback instead of the named `why`
  every other refusal of the put-back gives, halfway through: after `_clear()` has run, before the
  edits are given back. `put_back_from` still names the tree, so no edit is lost, but the way on
  is a person reading the traceback.

## Outcome

- A put-back removes a left path only when the path itself, and every parent of it below the
  worktree's root, is inside the worktree and not a symlink; a symlink at the path itself is
  removed as a link, never followed.
- A left path it won't or can't remove (a symlinked parent, a path outside the worktree, a
  directory, an `OSError`) makes `_clear()` return a `why` naming the path, which the put-back
  reports as it reports git's refusals today, and makes `_give_back()` say it couldn't give them
  all back, never a traceback.
- Nothing else a put-back does changes.

## Adds or removes

Adds one small helper both functions call in place of their two `unlink` loops. Nothing simpler
underneath would do: letting git remove the paths (`git rm`, `git clean`) handles a symlinked
parent but not a path a round turned into a directory of untracked files, and would widen what the
put-back may delete.

## Approach

- In `plugins/factory/scripts/train.py`, a helper (`_remove_left(tree, path) -> str | None`, or
  similar) used by both `_clear()` and `_give_back()` for each path the target tree lacks: walk the
  path's parents from `tree` down, refusing one that is a symlink or a non-directory; refuse a path
  whose resolved parent isn't under `tree.resolve()`; unlink the path itself (a symlink as a link,
  `missing_ok=True`); refuse a directory; catch `OSError` and return why, naming the path.
- `_clear()` returns the first such why, prefixed as its other refusals are, before anything else
  is removed where it can check every path first; `_give_back()` counts any as `failed`, so its
  message says it couldn't give them all back, and names the path.
- Tests in `plugins/factory/tests/` beside 634's put-back tests: a left path under a symlinked
  parent pointing outside the worktree is not removed and the outside file survives, with the
  put-back reporting why; a left path that became a directory gives a why, not an exception; each
  fails against today's code. 634's existing put-back tests still pass.

## Affected

- **Area:** a landing train's put-back of a change (`train --eject`, `train --stop`, a marshal's or
  a gate's ejection).
- **Files & components:** `plugins/factory/scripts/train.py` (`_clear()`, `_give_back()`), its
  tests.
- **Downstream:** anyone whose landing train puts a change back.
- **Contracts:** `train.py` is sensitive (`[review] sensitive`); a put-back's refusal leaves the
  change as it stood (634 R7); no git call names the base branch.

## Constraints

- Never follow a symlink out of the worktree, and never remove a directory.
- A put-back that refuses still leaves the edits where they were, as 634 does.

## Open questions
