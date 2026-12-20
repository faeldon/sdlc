---
id: 495
slug: one-record-reader
tier: 2
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T09:11Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-14
depends_on:
serves: [O5]
origin: self
---

# 495 — One reader of a factory run's records, loaded by both scripts, in place of pinned copies

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`scripts/factory_records.py` holds core's copies of how `factory.py` parses the files a run
leaves in a change's folder: its decision, ledger, rounds, gate records, park, hold, steps and
landing records. Each record `factory.py` adds or changes needs its parsing copied there under the
same name, and `tests/test_modules.py` pins each copy against the original
(`test_every_shared_name_is_the_factorys`, plus one pin test per record family: park, hold and the
rest). The module is 3,309 lines and holds 339 top-level names. It was touched by 26 of the last
retrospective's 117 changes, 12 of the last 30, and by 57 commits since 2026-12-01.

The pins catch a constant or regex whose value drifts, but not a rule. A function copied into both
scripts can be wrong in both the same way, and nothing compares them: 2026-12-20-6 was one rule
missing from both copies. Each record change pays twice, once to write it and once to copy it, and
the review reads both copies.

The retrospective of 2026-12-20 raised it (M35: core reads a run's records without copying each
rule by hand).

## Outcome

A run's record is parsed in one place. One pure module holds the readers both scripts share, and
`factory.py` and core both load it by path. `factory.py` still never imports `sdlc.py`, and core
still never runs `factory.py`. A record the factory adds or changes is written in that module
alone, with no copy and no pin to add.

- `tests/test_modules.py` no longer compares a copy with an original for the names that moved. In
  their place, a test pins that both scripts load the one module and that no second copy of a
  moved name is defined in either.
- `factory_records.py` keeps only what is core's alone, or is gone. What stays in `sdlc.py` (its
  own rules over the fields: `needs_of()`, `column()`, `seen_stage()` and the rest) is unchanged.
- `status`, the board, the hand gate, close's measure step and the retrospective read the same
  fields as today, checked by the tests that cover them now.
- AGENTS.md's map and the modules' docstrings say where the one reader lives and who loads it.

- **Moves O5:** fewer lines and files touched per factory record change. The next retrospective's
  `repeats` and `hotspots` no longer put `scripts/factory_records.py` near the top.

## Adds or removes

It removes the copies and most of their pins, and adds one module loaded from two places. Removing
the module outright doesn't do the job, because core must read a run's records without the factory
installed. Merging the two scripts doesn't either, since that breaks the boundary that keeps the
factory optional.

## Affected

- **Area:** the boundary between core and the factory: how each reads a run's records.
- **Files & components:** `scripts/factory_records.py` (moved or narrowed);
  `plugins/factory/scripts/factory.py`, `landing.py`, `holding.py`, `parking.py` and
  `run_state.py` (their parsing replaced by the shared module's); `scripts/sdlc.py`'s loading of
  it; `tests/test_modules.py`; AGENTS.md's *Modules loaded by path* and *The factory* paragraphs.
- **Downstream:** every reader of a run's records: `status`, the board, the hand gate, close's
  measure step, the retrospective's `autonomy` and `spec`, and every `factory.py` command. Hosts
  see no change in what they read.
- **Contracts:** AGENTS.md's *`factory.py` never imports `sdlc.py`*; the *Modules loaded by path*
  rule (loaded by path, never imported, pure: no subprocess and no import of `sdlc.py`);
  `test_sdlc_loads_nothing_from_plugins` (sdlc's cached copy carries the factory's folder and never
  loads it); the factory running `sdlc`'s own version (`sdlc_path()`).

## Constraints

- Core works with the factory not installed, so the one module must ship in the `sdlc` plugin, or
  core must load it from where it ships without the factory.
- The module stays pure, like `metrics.py`: no subprocess, no git, nothing done at load but
  defining names. Records from history still come in through the caller's `show` and `listing`.
- No record's format changes, so a run's folder written before this change reads the same after.
- The factory's commands that don't land a change must still run wherever they run today. If
  loading the shared module needs `sdlc_path()`, its refusal must say why, as landing's does.

## Open questions

- ~~Where does the one module live, and how does `factory.py` find it?~~ Resolved: under `sdlc`'s
  `scripts/` as `run_records.py`, loaded by `factory.py` from beside the `sdlc.py` `sdlc_path()`
  names (spec R1, R3, R4).
- ~~Which of `factory.py`'s parsers move in this change?~~ Resolved: every name both sides define,
  in one change (spec R5, Design).
- ~~Is a copy the two read differently a bug to fix here?~~ Resolved: kept apart, listed in
  `KEPT_APART`; merging one is a later change (spec R5, R8).
- ~~What happens to the other pinned copies outside `factory_records.py`?~~ Resolved: out of scope
  (spec Boundaries).
