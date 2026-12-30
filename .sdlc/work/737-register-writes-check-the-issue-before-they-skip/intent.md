---
id: 737
slug: register-writes-check-the-issue-before-they-skip
tier: 2
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T15:13Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-59, 2026-12-30-60, 2026-12-30-62, 2026-12-30-48]
depends_on:
serves: [O2]  # proposed from 2026-12-30-59: O2 (Nothing lost), as 715 served
origin: self  # proposed from 2026-12-30-59
fixes: [2026-12-30-59, 2026-12-30-60, 2026-12-30-62]
---

# 737 — A register write is skipped only when its GitHub issue already shows it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

With the register on GitHub issues, `inbox-commit` can exit 0 with the register not as the person
approved it. Each write is recorded in `sdlc-register-sends.json`, in the clone that made it, and one
recorded `done` is skipped for good. The record is there so that a stopped run can be run again, and
because GitHub's listing can lag a write. But it isn't proof of what the issue holds now. All of
these were reproduced on today's code with the test suite's fake `gh`, except the last, which was
found by reading:

- **Another clone's edit in between (2026-12-30-60).** One clone sets an entry to B, a second sets it
  to A, and the first sets it to B again: nothing is written, and the run reports an `Update`. A hand
  edit on GitHub does the same, and a label removed by hand isn't put back, though the module says it
  is. At worst the entry goes: two clones move the only nit of a theme back and forth, the first
  clone's record names a theme issue the second has closed, nothing is posted, and the issue that
  does hold the nit is closed as empty. 715 fixed this for edits made from one clone.
- **A stopped move (2026-12-30-59).** Moving an entry to another issue posts it there, then marks the
  old comment moved. If the answer to the post is lost, the rerun posts a second copy. If the new
  issue has the lower number, any failure of the second write is enough: the rerun finds the entry
  where it should be and never marks the old one. Either way the register holds it twice, and
  retiring it again with the same reason reports success and changes nothing.
- **A renumbered entry (2026-12-30-62).** An entry whose id a teammate filed at the same moment gets a
  new id, but only its comment is edited. The issue's body keeps the old id, and since 715 that stops
  any later change to the issue's title. A run stopped after the comment's edit can't be resumed: its
  rerun is refused as already in the register.
- **Design notes and triage verdicts (2026-12-30-48).** `_post_once()` has the same skip: notes or a
  verdict set back to text posted earlier are never posted again, so the replaced ones stay newest.

- **Moves O2:** an edit a person approved is on GitHub, or the command says it isn't.

## Outcome

- Setting an entry's text, priority, theme, title or kind reaches GitHub whoever changed it last: this
  clone, another one, or someone by hand. What `entries` then reads is what was approved.
- An entry never leaves the register because of an edit that kept it.
- A move stopped at either write and run again ends with the entry on one issue and the old comment
  marked moved. An entry already held twice by an earlier stop can be cleared by retiring it.
- A renumbered idea's or bug's own issue carries its new id, and follows its title from then on. A
  stop part way is finished by running the same edit again, and never uses up a second id.
- Design notes and a verdict set back to earlier text are posted, so the newest one is the approved
  one.
- A run stopped at any write and run again still writes nothing twice, even while GitHub's listing
  lags.
- Each of these has a test that fails on today's code, or guards what must not change.

## Adds or removes

It replaces the trust in an old record with a look at the issue. When a record says `done` and the
listing disagrees, the write reads that one issue directly, with a call the tracker already has
(`issue()`), and skips only if the issue shows it. A run that finds nothing in dispute makes no extra
call. It adds no config key, no time window and no new state file.

## Affected

- **Area:** the register on GitHub issues.
- **Files & components:** `scripts/register_github.py` (`_Run.once()`, `_Run.holder()`,
  `_Run.post()`, `_Run.retitle()`, `_update()`, `_retire()`, `_settle()`, `_renames()`, `view()`,
  `_post_once()`), `tests/test_register_github.py` and its fake `gh`, `docs/REFERENCE.md` (the
  register on GitHub issues). `scripts/trackers/github.py` only if `issue()` lacks something needed.
- **Downstream:** every repo with the register on issues. `/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage`,
  `/sdlc:retro`, close and the register move (589) all write through this module.
- **Contracts:** a write is recorded before it is sent and never made twice; issue text is untrusted,
  and an entry is read only from a member's comment; a tracker decides nothing; ids are never handed
  out twice.

## Constraints

- An issue someone else filed, or one a change has taken, keeps its own title and body.
- A copy of an entry is recognised by its own text as well as its id, since a teammate's entry can
  carry the same id.
- When the direct read fails, the write fails with why, and a rerun finishes it. It never guesses.
- An existing `sdlc-register-sends.json` keeps working, with nothing to migrate.
- `scripts/closing.py` isn't touched: the id clash at a local close (2026-12-30-61) is a change of its
  own, waiting on 726, which is moving that code.

## Open questions

- ~~When should a recorded write be sent again?~~ Resolved: when the issue, read directly, doesn't
  show it. A time window is under the spec's *Alternatives rejected*.
