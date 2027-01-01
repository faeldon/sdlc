---
id: 799
slug: unit-changelogs-and-newer-register-reading
tier: 1
impact: patch
stage: shipped
created: 2027-01-01
opened: 2026-12-31T23:58Z
updated: 2027-01-01
shipped: 2027-01-01
idea: [2026-12-31-69, 2026-12-31-68]
depends_on:
serves: [O2]
origin: host
closes:
fixes: [2026-12-31-69]
---

# 799 — Each release unit gets its own changelog, and the register's copy keeps the newer reading

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two small faults, in different files, where something newer or right is replaced or left half done.

- **`{name}` in a release's `changelog` is never filled** (`2026-12-31-69`, issue #799).
  `docs/REFERENCE.md` says a unit's `changelog` may hold `{name}`, but `_resolve_units()` copies
  `[release]`'s as it is written. With `changelog = "units/{name}/CHANGELOG.md"`, `release` stops on a
  `FileNotFoundError` after it has set the version files, and leaves them edited, so the next run is
  refused over uncommitted changes. With `changelog = "CHANGELOG-{name}.md"`, every unit's notes are
  committed to one file of that literal name. Nothing warns.
- **An older reading of the register can replace a newer one** (`2026-12-31-68`). With the register on
  GitHub issues, `fresh()` in `scripts/register_github.py` lists the issues, then takes the lock and
  saves. If session A lists first, session B lists after a new entry was filed and saves, and A saves
  last, the copy holds A's list. For up to five minutes `status` and the board don't show the new entry.
  807 stopped two updates losing each other's changes, and left this case out.

## Outcome

- With two units and either `changelog` line above under `[release]`, `sdlc.py config` shows each unit's
  `changelog` with its own name in it, and `release` writes each unit's notes to that unit's file.
- A changelog that can't be written, such as one in a folder that doesn't exist, fails the release
  with the reason in `refusals`, no traceback, and every file as it was before the run. A rerun finds a
  clean checkout.
- When two readings of the register overlap, the copy holds the one that asked GitHub later, whichever
  saves last.
- **Moves O2:** a filed entry no longer drops out of view, and a failed release leaves nothing half
  done.

## Adds or removes

It fills a placeholder the docs already promise, gives the changelog step the put-back that `after_bump`
and `prepare` have, and adds one comparison before a save. Removing `{name}` from the docs instead
would leave hosts naming a changelog on every unit. No key, command or step is added.

## Affected

- **Area:** releasing with units; the register's local copy on GitHub issues.
- **Files & components:** `scripts/sdlc.py` (`_resolve_units()`, `_add_section()`),
  `scripts/register_github.py` (`fresh()` and the module's docstring), `tests/test_release_units.py`,
  `tests/test_register_github.py`, and `docs/REFERENCE.md` where a line stops being true.
- **Downstream:** hosts with `[[release.unit]]`, through a local release or a pull request; every
  reader of the register's copy.
- **Contracts:** a config key keeps its documented meaning; the register's copy keeps its shape.

## Constraints

- A changelog with no `{name}`, one named on a unit, and a repo with no units all behave as today.
- Several units sharing one changelog still each get a section headed with the unit's name.
- The lock is never held around a call to GitHub.
- `sdlc-register.json` keeps its shape, so a session on an older version still reads it.
- A copy that is missing, damaged or stamped in the future never blocks a save.
- A copy that can't be locked or saved still fails neither the reading nor a write.

## Open questions

None.

## Approach

Tests first, each failing today.

**Changelog.** `_resolve_units()` replaces `{name}` in a named unit's `changelog`, its own or the one it
takes from `[release]`, with the unit's name. It is a plain text replacement, so any other brace in a
path stays as it is. Everything that reads a unit's changelog already goes through there: the step that
writes it, the check for a shared file, and the record a release through a pull request keeps.

`_add_section()` returns why it couldn't read or write the file, after calling `_restore_release()`, as
`_after_bump()` does. The put-back must itself cope with a path whose folder isn't there. No missing
folder is created: a wrong path should be said, not made.

**Register.** `fresh()` stamps its reading when it starts asking GitHub, not after, and saves that as
`checked`. Under the lock, it loads the copy: if the copy is whole, and its `checked` is later than this
reading's and not in the future, another reading asked GitHub later, so the copy is left as it is,
`wrote` included. Otherwise it saves as today. The stamp needs to be finer than a second, or two readings
in the same second tie. The caller still gets a reading GitHub gave.

The existing two-updates test gains a case with two readings, the older one saving last.
