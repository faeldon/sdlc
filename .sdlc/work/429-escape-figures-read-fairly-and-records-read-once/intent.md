---
id: 429
slug: escape-figures-read-fairly-and-records-read-once
tier: 2
impact: minor
stage: shipped
created: 2026-12-17
opened: 2026-12-17T14:46Z
updated: 2026-12-18
shipped: 2026-12-18
idea: [2026-12-10-1, 2026-12-10-2, 2026-12-10-3, 2026-12-16-3]
depends_on:
serves: [O4, O5]
origin: self
---

# 429 — The retrospective's escape figures read fairly, and each change's records are read once

## Problem

The retrospective's quality figures can mislead, and it reads the same records many times to make
them. Three gaps 328 left in how escapes (bugs found after a change landed) are counted, and one in
how `retro()` reads history:

- **Escapes are counted in the window the bug was reported in (2026-12-10-1).** `bugs_retro()`
  (`scripts/retro.py` ~4893, its `window_rate()` ~5006) gives a window's escape rate by when each
  bug was reported, so bugs from changes closed long before the window count against it: one
  retrospective's 0.39 counted 13 escapes from changes closed before its window and read as a
  fourfold rise.
- **Versions are compared at different ages (2026-12-10-2).** The rate by plugin version sets a
  version whose changes closed days ago against one whose changes have had weeks to show a bug, so
  the newer version always looks better.
- **A finding "on an escape's paths" counts when it only shares a file (2026-12-10-3).** A review
  finding counts as having been near an escape when it touched the same file, though 216's 7 and
  244's 5 such findings named only 1 of their 6 escapes.
- **Each change's records are read several times (2026-12-16-3).** `report_figures()` (~3466) reads
  every change in the window separately for autonomy, specs, cost and the pipeline, each through
  `_records_at()` (~929), one uncached `git show` per file: a change's `decision.md` is read three
  times, its `Close` message twice, `runs/ejections.jsonl` and its build listing twice. In
  `tests/test_retro.py`'s durations each change in the window adds 0.4 to 0.7 s to one `retro()`,
  and the file's full calls take about four-fifths of its 450 s. None of it is profiled yet.

## Outcome

- The escape rate is also reported by the window the introducing change closed in, beside the
  window the bug was reported in, with how many of a window's escapes came from changes older than
  it; the report says which reading each figure is.
- The rate by plugin version is given over an equal horizon past each change's close, and a
  version's row is shown only once every version compared has had that horizon.
- A finding counts against an escape only when it names the bug or its rule, never for sharing a
  file; the old "on its paths" count is dropped or labelled as such.
- `retro()` reads each change's records once per call: first profiled (git processes per `retro()`
  by caller, on a window of about ten factory changes, recorded in `notes.md`), then the repeats
  removed where the count shows them, with every figure unchanged by the memo alone.
- Tests cover each new reading (an escape from an older change, a version not yet at the horizon,
  a finding that shares a file without naming the bug) and that a `retro()` with the memo gives the
  same report as without it.
- `./check.sh` passes, and `tests/test_retro.py` runs faster than before.
- **Moves O4:** the retrospective's quality figures say what happened, so its direction rests on
  them.
- **Moves O5:** a retrospective costs less to run as history grows.

## Affected

- **Area:** the retrospective.
- **Files & components:** `scripts/retro.py` (`bugs_retro()`, `window_rate()`, `report_figures()`,
  `_records_at()`), `scripts/factory_records.py` and `scripts/sdlc.py` where they read the same
  records, the report template, `docs/REFERENCE.md`'s *Retrospectives*, `tests/test_retro.py`.
- **Downstream:** every retrospective report; the `sdlc:insight` agents that answer from its
  figures; the direction doc the retrospective writes.
- **Contracts:** `retro()` is read-only but for its report; `retro.py` and `factory_records.py` are
  loaded by path and bound to `sdlc.py`'s live globals; metrics trailers are read, never redefined;
  an item no record could show is `unmeasured`, never `unused`; `factory_records.py`'s copies of
  `factory.py`'s parsing stay pinned.

## Constraints

- A memo lives for one `retro()` call only: nothing cached across calls or written to disk.
- Figures from closed history keep their meaning where this change doesn't name a new reading.

## Open questions

- ~~How long is the equal horizon for comparing versions: a fixed number of days, or the youngest
  version's age?~~ Resolved: a fixed 28 days, a module constant (spec R5).
- ~~Should the old by-report-window escape rate stay in the report beside the new one, or be
  replaced?~~ Resolved: kept and labelled beside the new one (spec R3, R4).
