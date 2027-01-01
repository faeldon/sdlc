---
id: 812
slug: change-records-for-every-repo
tier: 2
impact: minor
stage: shipped
created: 2027-01-01
opened: 2027-01-01T04:30Z
updated: 2027-01-01
shipped: 2027-01-01
idea: 2027-01-01-3
depends_on:
serves: [O4, O5]
origin: self
---

# 812 — The change records answer for every repo, and the file is reused until something changes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

811 added `sdlc.py records`, which answers a query about the repo's closed changes. Two things keep
it from being worth much outside this repo.

- **It is nearly empty for a change built by hand.** Its tables hold agent sessions, gate attempts
  and the lines and tests a failed gate named, and nearly all of those come from factory runs. On
  2027-01-01, all 607 of this repo's factory changes had a gate recorded, and 5 of its 90 built by
  hand. In the other repos read it was all 423, and 10 of 146. Yet closing any change, by hand or by
  the factory, already writes what its review found, the bugs it fixed and what introduced them, and
  its time, tokens and stops per stage. None of it can be queried. The person's words: "we want the
  host to take advantage of this database as well for their own retrospective."
- **The stored file saves nothing.** Every query rebuilds the whole file first, 3.7 seconds here,
  where a query on the file already there takes 0.01. `/sdlc:retro` and `/sdlc:survey` don't read it
  at all: each builds its own copy in memory. The person's words: "doesn't it defeat the purpose of it
  being a cache?"

## Outcome

- In a repo with no factory, no GitHub, no product doc and only changes built by hand,
  `sdlc.py records` can answer "what did review find, and what got through?", and how long each stage
  took, in tokens, minutes and stops.
- The new tables are filled from what closing any change writes. What only a factory run records,
  such as which reviewer raised a finding, is null elsewhere.
- A figure a change closed before it was recorded is null, never 0.
- A second query with nothing changed in between doesn't rebuild the file, and says so.
- Anything the file was built from, changed alone, makes the next query rebuild it: the base branch's
  latest commit here, the same in each listed repo, the saved test names, the plugin's version, and
  the settings it reads. Each has a test.
- `/sdlc:retro` and `/sdlc:survey` read the same file, and every figure they print is the same as
  before.
- **Moves O4:** a retrospective in any repo can put its own question to its own changes, built by hand
  or not.
- **Moves O5:** a query, a retrospective or a survey pays for the rebuild only when something has
  changed.

## Adds or removes

It adds tables and a check of whether the stored file is still current. It removes the rebuild on
every query, and the second copy the retrospective and the survey build in memory.

811 chose to rebuild each time so that there was no staleness rule to get wrong. This change takes
that rule on. Dropping the file and building in memory every time would also end the waste of storing
it, but every query would still pay the full rebuild. Adding only the new changes to the file is
turned down: a full rebuild is quick and can't drift from git. Nothing refreshes the file when a
change closes, since that would miss a teammate's changes, which arrive by a pull.

## Affected

- **Area:** the change records, and the figures the retrospective and the survey read from them.
- **Files & components:** `scripts/change_records.py` (the tables), `scripts/retro.py`
  (`cmd_records()`, `_records_conn()`, `_records_hosts()`, and where the failures are read),
  the readers that already parse these lines (`scripts/metrics.py`'s `parse_trailers()`, `sdlc.py`'s
  `findings_entries()`), `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`.
- **Downstream:** anyone who runs `sdlc.py records`, and every host that runs `/sdlc:retro` or
  `/sdlc:survey`. `2027-01-01-4`, saved questions, is built on this.
- **Contracts:** no host named in anything committed or printed; modules loaded by path, and a pure
  one runs no subprocess; `records` stays out of `READ_ONLY` and `ALLOW_RULES`; the trailer format is
  read, never redefined; the scripts run on Windows.

## Constraints

- Git stays the only source. The file holds nothing git doesn't, is never committed or in a checkout,
  and deleting it loses nothing.
- The existing readers are reused. A second parser of the same lines would drift from them.
- The tables and columns 811 shipped keep their names and meaning.
- A query still can't change the file or reach anything else.
- A stale answer is worse than a slow one: when it can't tell whether the file is current, it
  rebuilds.
- The name stays "change records": "metrics" already means the `Sdlc-*` lines on a `Close` commit.
- Out of scope: saved questions (`2027-01-01-4`), `retro.indicators`' rows, and any cloud store.

## Open questions

- ~~Which of the new rows may be shown from other repos, in the plugin's own repo?~~ Resolved: counts
  and fixed words alone (R6).
- ~~How are changes closed before a line was recorded shown?~~ Resolved: null, never 0 (R1, R2, R4).
- ~~On GitHub issues, a fixed bug's severity and what introduced it may be held only on GitHub. Does
  the file leave them null, or read what the repo already keeps locally?~~ Resolved: null, and
  building the file never asks GitHub (R4).
