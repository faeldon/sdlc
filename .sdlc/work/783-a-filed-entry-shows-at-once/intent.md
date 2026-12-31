---
id: 783
slug: a-filed-entry-shows-at-once
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T02:51Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-40
depends_on:
serves: [O2]
origin: self
fixes: [2026-12-31-40]
---

# 783 — An entry just filed on GitHub issues shows in the register at once

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

With the register on GitHub issues, an entry just filed can be missing for up to five minutes.

A write ends by reading GitHub's issue list again and keeping that as the local copy. The list can
lag a write by several seconds, so the copy can lack the new entry. Every reader that only shows is
then served that copy for 300 seconds. It happened here: an entry was posted, the copy was saved
eight seconds later without it, `sdlc.py entries` left it out, and `/sdlc-factory:build <id>` refused
with "no entry in the register has that id".

An edit, a retirement or a seed taken by a change can lag the same way: the old text, or an entry
that has gone, shows until the copy is read again. The register already allows for this lag when it
checks whether its own write landed (587, 737), by reading the issue itself. The copy doesn't.

## Outcome

- Right after `inbox-commit` files an entry, `entries`, `status` and `/sdlc-factory:build <id>` find
  it, whatever GitHub's list shows.
- Right after an edit, a retag, a retirement, or a change taking a seed or giving it back, the copy
  shows the entry as it was written.
- A later read of the list inside those five minutes doesn't bring the old state back.
- An issue that can't be read directly never fails the write: the copy keeps what the list said, as
  today.
- With nothing written in the last five minutes, a read makes the calls to GitHub it makes today.
- **Moves O2:** an entry a person filed is there when they look for it.

## Adds or removes

It adds one short list to a file the register already keeps, and one read per issue just written.
Dropping the final read of the list would remove a step instead, but the next reader would then ask
GitHub's list itself and meet the same lag. Waiting before reading would slow every write and still
guess at how long the lag lasts.

## Approach

All in `scripts/register_github.py`.

- **Remember what was written.** `REGISTER_CACHE` gains `wrote`: each issue number a register write
  touched, with the time. Record it where the writes already pass, once each has succeeded:
  `_Run.once()`, for the issue written and the one just opened, `adopt()`, `give_back()` and
  `_post_once()`. Numbers older than `REGISTER_EVERY` seconds are dropped as it is saved. A write that
  can't save the list goes on.
- **Read those issues themselves.** `fresh()` reads the list as today, then reads each issue in
  `wrote` younger than `REGISTER_EVERY` directly, with the tracker's `issue()`, and that reading takes
  the list's place in what it returns and saves. A closed one is kept with its state, which `view()`
  already skips. One that can't be read leaves the list's own.
- **Keep `wrote` through every save** of the copy, the save after a failed read included, and read a
  copy with no `wrote`, or a damaged one, as holding none.
- `ids_used()` and how ids are given out stay as they are.
- **Tests**, in `tests/test_register_github.py`, with the fake `gh`'s `FAKE_GH_LAG`, each failing on
  today's code: a filed idea and a filed nit are in `read()` at once; an edit shows its new text; a
  retired entry is gone; an adopted seed's issue has the change's labels in the copy; and a second
  `fresh()` inside the window doesn't bring the old state back. Then: a direct read that fails leaves
  the write done and the list's copy; and with nothing written lately, `fresh()` makes no extra call,
  by the fake's call log.
- `docs/REFERENCE.md`, where it says how long the copy is kept, says an entry just written shows at
  once. The module's docstring says what `wrote` holds.

## Affected

- **Area:** the register on GitHub issues
- **Files & components:** `scripts/register_github.py`, `tests/test_register_github.py`,
  `docs/REFERENCE.md`
- **Downstream:** hosts whose register is on GitHub issues: one more GitHub read per issue just written
- **Contracts:** a write with no WAIT, state like the main lock (`REGISTER_CACHE`'s own); core never
  calls `gh`; the tracker never reads `.sdlc/`

## Constraints

- No new file, config key or command.
- The board's readings still never ask GitHub.
- A copy written by an older version is still read, and an older version still reads the new one.

## Open questions
