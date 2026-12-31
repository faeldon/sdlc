---
id: 807
slug: register-copy-keeps-every-update
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T12:01Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-56
depends_on:
serves: [O2]
origin: self
---

# 807 — The register's copy keeps every update, and uninstall lists a passage in an imported guide

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

With the register on GitHub issues, `scripts/register_github.py` keeps a short-lived copy of it
(`REGISTER_CACHE`, in the git common dir) for the commands that only show. 783 and 795 left four small
gaps, three of them about that copy.

- **Two processes at once can lose an update to the copy** (`2026-12-31-56`). `_touched()` and both of
  `fresh()`'s saves, the one after a failed read included, load the whole copy, change part of it and
  save it back with no lock. Older `holders` can be saved over newer ones, or a `wrote` mark dropped,
  so an entry just written may not show. 783 covers only a write made while `fresh()` reads GitHub. The
  copy then lags, normally for `REGISTER_EVERY` (5 minutes) at most, and nothing on GitHub is lost.
- **A damaged copy can stop a command** (nit `2026-12-31-57`). `_wrote()` keeps a key that passes
  `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects. `fresh()` then raises
  `ValueError`, which its callers don't catch, instead of reading the mark as none. `ids_used()` and
  `adopting()` test keys of the send record (`REGISTER_SENDS`) the same way.
- **A docstring is out of date** (nit `2026-12-31-58`). The GitHub tracker's `issue()` says "The
  register reads it three ways". Since 783, `fresh()` reads it a fourth way.
- **Uninstall misses the passage in an imported guide** (nit `2026-12-31-63`). Its `mentions` read only
  `docs.policy` and `docs.context`. A passage setup put in a file that `CLAUDE.md` only imports, such
  as `docs/GUIDE.md`, is never listed, so the person isn't told to take it out.

## Outcome

- Two processes changing the register's copy at once each keep what the other saved: no `wrote` mark
  and no newer `holders` is lost between one's load and its save.
- No reader waits on a landing or on GitHub for that: the copy's lock is held only while the copy is
  loaded, changed and saved.
- A copy or a send record with a key such as `'²'` reads as if the key weren't there, and no command
  stops on it.
- `issue()`'s docstring names all four of the register's reads.
- `/sdlc:uninstall` lists the guide passage's lines, by path and line number, when the passage is in a
  guide that `CLAUDE.md` imports, and lists no line twice.
- **Moves O2:** an entry just written isn't dropped from the copy by another session's reading.

## Adds or removes

It adds one lock file, beside the copy in the git common dir. Without a lock, moving `wrote` to a
file of its own would still let two writes drop each other's marks. `_main_lock()`, which exists, would
do the job but close holds it through its GitHub writes, so `status` would wait on a landing. The other
three correct a condition, a docstring and a list of files, and add no rule.

## Affected

- **Area:** the register on GitHub issues, and uninstall's plan.
- **Files & components:** `scripts/register_github.py` (`_touched()`, `fresh()`, `_wrote()`,
  `ids_used()`, `adopting()`, its docstring), `scripts/trackers/github.py` (`issue()`'s docstring),
  `scripts/sdlc.py` (`uninstall_plan()`), `skills/uninstall/SKILL.md`, `docs/REFERENCE.md`,
  `tests/test_register_github.py`, `tests/test_setup_lifecycle.py`, `tests/test_modules.py`.
- **Downstream:** a host whose register is on GitHub issues, and a host that uninstalls. Neither has
  anything to do.
- **Contracts:** `AGENTS.md`, *Updates* (state in the git common dir with no WAIT, in the fixed words
  `tests/test_modules.py` checks), and *The scripts run on Windows* (no `fcntl` or `msvcrt` import at
  the top of a script).

## Constraints

- The lock is never held around a call to GitHub, and it is not `_main_lock()`.
- The board still reads only the copy, and asks GitHub nothing.
- A copy, or its lock, that can't be written leaves the register write and the reading as they are
  today: neither fails for it.
- The shape of `sdlc-register.json` stays the same, so an older session beside a newer one still reads
  it.
- A slower `fresh()` that read GitHub earlier and saves later is out of scope: a lock doesn't settle
  which reading is newer.

## Open questions

None.

## Approach

Nits taken in: 2026-12-31-57, 2026-12-31-58, 2026-12-31-63.

- **The lock.** Add a small context manager in `scripts/register_github.py` that takes an exclusive
  lock on a file of its own in the git common dir, through `closing.py`'s `_lock` and `_unlock`, which
  already cover Windows. Hold it around the load, change and save in `_touched()`, in `fresh()`'s
  failure branch and in `fresh()`'s closing save, and nowhere else. In `fresh()`, the GitHub reads
  finish before it is taken. A test for each pair (two `_touched()`, a `_touched()` against `fresh()`'s
  save, a `_touched()` against its failure save) puts the second between the first's load and its save,
  and fails without the lock. Another holds `_main_lock()` and shows a reading doesn't wait on it.
- **The keys.** One helper says whether a key is an issue number `int()` takes (ASCII digits alone), and
  `_wrote()`, `ids_used()` and `adopting()` use it. Test each with a `'²'` key.
- **The docstring.** `issue()` says four ways, and names `fresh()`'s.
- **Uninstall.** `uninstall_plan()` keeps the one `guide_passage()` reading it already makes, and adds
  its `present` to the files it reads for `mentions`, each path once however it is written
  (`./AGENTS.md` and `AGENTS.md` are one). The uninstall skill and `docs/REFERENCE.md` say so. Test with
  a `CLAUDE.md` that only imports `docs/GUIDE.md`, the passage in the guide.
