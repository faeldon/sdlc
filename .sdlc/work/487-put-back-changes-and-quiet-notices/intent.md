---
id: 487
slug: put-back-changes-and-quiet-notices
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T04:39Z
updated: 2026-12-20
shipped: 2026-12-20
idea: [2026-12-20-21, 2026-12-20-22]
depends_on:
serves: [O6]
origin: host
fixes: [2026-12-20-21, 2026-12-20-22]
---

# 487 — A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three small things the factory says or checks are wrong, each found in use.

**2026-12-20-21 (bug, med): status names `/sdlc:close` for a change a stopped train put back.** When
a landing train stops, it can leave changes committed on their branches at `stage: shipped`, put
back to their pre-train commits. `status` and the board then list each with `→ /sdlc:close NNN`
(`_close_line()` in `scripts/sdlc.py`), as for a change shipped by hand. Closing it by hand lands
it without the train's tip gate; the right step is `/sdlc-factory:land NNN`, which stacks and gates
it. Seen in another repo, where the supervisor had to tell the person to ignore status's advice for
two put-back changes. The factory already tells such a change apart (`_unlanded_shipped()` in
`factory.py`: no `Close` commit on the base, and its landing commit in its worktree), but core's
status and board don't.

**2026-12-20-22 (bug, low): notices that don't apply repeat.** The session-start update hook says
the installed plugin is 1.15.0 while the session runs 2.0.0 read in place from a clone. And the
note that the running `claude` is newer than the one whose Bash rule matching was last rechecked
(`rules_note()`) is printed on every `factory.py agent` exit, so a supervisor sees it dozens of
times a day and filters it out of what it tells the person. Seen in another repo, and in this
session's own runs today.

**2026-12-20-28 (nit, tests, S): `STEP_GIT_BOUND` is stale.** `tests/test_train.py` sets it to 156
under a comment that says the bound is 142 plus 10%. The base already measures 156, exactly at the
bound, so the next change that adds one git call to `land`, `gate --land` or `land --close` fails
it with no headroom. Left undone by 484-landing-reuses-a-green-build-gate.

## Outcome

- `sdlc.py status` and the board name `/sdlc-factory:land NNN` for a change at `stage: shipped`
  that a train put back (no `Close` commit for it on the base branch, its landing commit in its
  worktree), and still `/sdlc:close NNN` for one shipped by hand. A test drives both.
- The session-start hook prints no installed-version line when the running copy is read in place
  from a clone. A test covers a clone with an older marketplace install beside it.
- `factory.py agent` prints the `claude` rules note once per newer `claude` version, the first exit
  that sees it, and not on later exits under the same version; `status` keeps its one line. A test
  shows the second exit under the same version says nothing.
- `STEP_GIT_BOUND` is measured again on the base as it is, set to that measure plus 10%, and its
  comment says the new measure, when and why, replacing the stale 142.

## Adds or removes

Removes repeats and a wrong command. It adds one read of an existing rule (a put-back change),
shared with the factory's `_unlanded_shipped()` as a pinned copy in core, and one field in the
factory's own `CLAUDE_SEEN` record (the version last told), not a new file. Nothing underneath can
be removed instead: the put-back state is real, and the notes are right once.

## Affected

- **Area:** `status` and the board's next step; the update hook; the factory's agent exit; one
  test bound.
- **Files & components:** `scripts/sdlc.py` (`_close_line()`, status's put-back reading),
  `scripts/board.py` (next step), `scripts/factory_records.py` (a pinned copy of the put-back
  reading, if core needs one), `scripts/updates.py` (`update_nudge()`), `plugins/factory/scripts/factory.py`
  (`rules_note()`'s caller at agent exit, `CLAUDE_SEEN`), `tests/test_train.py`
  (`STEP_GIT_BOUND`), and their tests.
- **Downstream:** the person reading `status` and the board; the supervisor reading agent exits;
  every later change that adds a git call to a landing step.
- **Contracts:** core never imports `factory.py`: a put-back read goes through
  `factory_records.py`'s pinned copies (`tests/test_modules.py`); the update hook only advises,
  one line or nothing, exit 0; `CLAUDE_SEEN` is a factory record core reads, its shape pinned.

## Constraints

- A change shipped by hand still reads `→ /sdlc:close NNN`.
- The update hook's exit stays 0 and its output one line or nothing.
- The rules note still appears once for each newer version, never silently dropped.

## Open questions

- Why the hook read 1.15.0 while running 2.0.0 from a clone: which copy's hook ran, the cache's or
  the clone's, and whether `in_place()` is asked of the right root.

## Approach

Read the put-back state in core the way `_unlanded_shipped()` reads it, through a copy in
`factory_records.py` pinned to the factory's, and have `_close_line()` and the board's next step
name `/sdlc-factory:land NNN` for it. Find which copy the session-start hook runs from and make
`update_nudge()` say nothing about the installed version when the running copy is read in place.
At agent exit, print `rules_note()` only when `CLAUDE_SEEN`'s newest version differs from the one
it last told, recorded in the same file; `status` keeps reading it as now. Remeasure the train's
git calls on the base and restate `STEP_GIT_BOUND` and its comment.

Nits taken in: 2026-12-20-28.
