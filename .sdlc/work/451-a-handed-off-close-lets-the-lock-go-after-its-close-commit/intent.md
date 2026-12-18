---
id: 451
slug: a-handed-off-close-lets-the-lock-go-after-its-close-commit
tier: 2
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T14:21Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-18-20
depends_on:
serves: [O3]
origin: self
---

# 451 — A handed-off close lets the main lock go once its Close commit is made

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Close holds `_main_lock()` from its merge to its `Close` commit, so no `File` commit comes between
the two (AGENTS.md, *Closing*). It lets go after the `remove folder` step
(`scripts/closing.py`, `_run_close_steps()`, the `hold.close()` after it). But in the plugin's own
repo, a close whose merge changed `scripts/` hands itself off to the merged script after the merge
(`_handoff()`, `ran == "merged"`), and `_handoff()` is called inside that hold: the parent passes
the lock through `LOCK_HELD_ENV`, waits on the child with a blocking `subprocess.run`, and lets go
only when the child exits. The child inherits the hold for its whole life (`_inherit_lock()`
keeps its depth at 1), so it never takes or frees the OS lock itself.

So everything the child does after its `Close` commit runs under the lock: telling the issues,
removing the worktree and branch, the push, the host's deploy (448, up to `DEPLOY_TIMEOUT`,
1800 s) and its cleanup (`CLEANUP_TIMEOUT`, 600 s). Meanwhile everything else that takes the lock
blocks with no timeout: `claim()` for a new change's number (which autopilot's `new` reaches),
`inbox-commit`'s `File` commits, `setup-commit`, `/sdlc:bug`'s upstream filing, `sdlc.py
deployed`, and the next close's merge in a landing train. A host's close never hands off, so this
is the plugin's own repo alone, where every landing that touches `scripts/` takes this path. 448's
builder noted it and its landing filed it as this seed: letting the parent's hold go once the
child has made its `Close` commit "would need the child to say so".

## Outcome

- In a close that hands off after its merge, the main lock is free from the moment the child's
  `Close` commit is made (after its `remove folder` step), the same point a close that doesn't
  hand off lets go. A `File` commit, a `new` or another close's merge can run while the child tells
  the issues, removes the worktree and branch, pushes, deploys and cleans up.
- The child says when it has made its `Close` commit, the parent lets go only then, and only a
  hold the parent itself took. Nothing comes between the merge and the `Close` commit, as now.
- After it lets go, every later lock the child takes (its deploy record's rewrite) is a real one,
  never a nested hold of a lock no process holds.
- A child that fails, or exits without saying so, leaves the parent releasing when it exits, as
  now. A child of an older parent, which doesn't ask, keeps today's behaviour.
- The `home` handoff, before the merge, is unchanged.
- AGENTS.md's *Closing* paragraph and closing.py's docstrings say the handoff inherits the hold
  until the child's `Close` commit, and no longer.
- A test shows another process taking the main lock while the handed-off child is still in its
  push, and the child's deploy record rewrite taking a real lock after the release.
- **Moves O3:** a landing in the plugin's own repo stops blocking every other session's register
  and number writes for the length of a push, a deploy and a cleanup.

## Adds or removes

Adds a release signal from child to parent, and a parent that waits on it. Removing something
underneath doesn't do the job: the hold is passed down so that the merged code makes the `Close`
commit under the merge's lock, which must stay; what goes is only the hold's tail after that
commit.

## Affected

- **Area:** close (`scripts/closing.py`), in the plugin's own repo's handoff path.
- **Files & components:** `scripts/closing.py` (`_handoff()`, `_run_close_steps()`,
  `_inherit_lock()`, `_lock_depth()`, `cmd_close()`), `AGENTS.md` (*Closing*),
  `tests/test_train.py` (the handoff tests), `tests/test_modules.py` (closing.py's names),
  `tests/test_windows.py`'s scans.
- **Downstream:** every close in this repo whose merge touched `scripts/`, so every factory landing
  of such a change; everything that waits on `_main_lock()` meanwhile. No host: a host's close
  never hands off.
- **Contracts:** close holds `_main_lock()` from its merge to its `Close` commit so no `File`
  commit comes between them, and a handoff inherits it through `LOCK_HELD_ENV` (AGENTS.md);
  `closed_changes()` reading each `Close` commit's first parent as its change; the scripts run on
  Windows (no `fcntl` at the top, `encoding="utf-8"` on every text `subprocess`, locks that belong
  to a process there).

## Constraints

- Nothing may come between a change's merge and its `Close` commit: the release only ever comes
  after it.
- No path in which the child drops a hold that a process still holds and won't release (a
  grandparent, or a parent that didn't ask): that deadlocks the child's next lock.
- The child must stop counting itself as holding the lock before it says so.
- A parent that is interrupted or fails while waiting must not leave the child running as if it
  held a lock no process holds.
- Works on Windows, where an `msvcrt` lock belongs to the process that took it and can't be handed
  over.
- The variables the handoff sets are taken out of the child's environment before any subprocess
  starts, as `LOCK_HELD_ENV` is.

## Open questions

- ~~How does the child say so: an exact line on its stderr that the parent reads as it runs, or a
  file in the git common dir the parent polls?~~ Resolved: one exact line on stderr carrying a
  token the parent made (spec R2, R5).
- ~~Does `_step_tell_issues` belong after the release?~~ Resolved: yes; the child signals at the
  point a close without a handoff already lets go, before telling the issues (spec R2).
- ~~With no `land_deploy` set, is another close's merge once the lock is free acceptable, or should
  the child stay under the lock until its push?~~ Resolved: acceptable, as a host's close already
  allows; the release stays at the `Close` commit (spec R2, R9, approved as drafted).
