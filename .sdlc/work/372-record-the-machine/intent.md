---
id: 372
slug: record-the-machine
tier: 2
impact: minor
stage: shipped
created: 2026-12-14
opened: 2026-12-14T01:59Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-14-21
depends_on: [370]
serves: [O5]
origin: self
---

# 372 — Record the machine each change ran on, so the retrospective compares durations like with like

## Problem

The retrospective reads stage and step times (gates, builds, reviews, the waits 359 added) as
wall-clock seconds, pooled across every change, but nothing records which machine a change ran
on. A change built on a machine with fewer cores looks slower, and a trend between two
retrospectives can come from a change in which machine did the work rather than from the
process: the person builds on machines of different sizes, and the figures can't tell them
apart.

What is recorded today: each factory change's `Close` commit carries `Sdlc-Use` lines
(`scripts/metrics.py`, 360), one a heavy step, with its wall seconds, CPU seconds, the
core-seconds it was given (`SDLC_CPUS` times wall), slot-seconds and peak memory. CPU seconds
are the work done, not the time waited, so they already compare better across machines than
wall time, but the retrospective doesn't use them that way, and nothing names the machine's
cores or memory. `[machine] slots` is only what the base branch's config said, not the machine
that ran the step. A change built by hand records no use at all.

## Outcome

- Each change's `Close` commit records the machine its work ran on, as a new `Sdlc-Machine:`
  trailer beside the existing ones (the metrics contract: extend, never redefine): its core
  count, its memory, and a `class`, a short hash of those facts, never the machine's name, host
  name, user or path, so nothing identifies the person's machine.
- The retrospective compares like with like: each duration it reports is broken down by machine
  class where more than one class is present, a per-core figure (CPU seconds, or wall times
  cores) is shown beside wall time, and it says when a trend between two retrospectives comes
  from a change of machine mix (for example, gates slower overall, but only on the smaller
  class).
- A `Close` commit from before the trailer, or one whose machine couldn't be read, is "machine
  unknown" in every figure, never guessed and never pooled into a class, as `unmeasured` already
  works.
- **Moves O5:** the retrospective's time figures say what the process costs, not which machine
  happened to run it, so a slowdown it reports is one worth acting on.

## Affected

- **Area:** close's measuring and the retrospective.
- **Files & components:** `scripts/metrics.py` (a new trailer, its writer and reader, the module
  docstring's contract), `scripts/closing.py` (`measure_change()` writing it), `scripts/retro.py`
  (durations by machine class, per-core figures, the mix note), possibly
  `plugins/factory/scripts/factory.py` and `scripts/factory_records.py` if the factory's
  `runs/machine-use.jsonl` rows record the machine each step ran on, `docs/REFERENCE.md`
  (*Metrics*, *Retrospectives*), `docs/FEATURES.md`, and tests.
- **Downstream:** every `Close` commit's trailers; the retrospective's report and its insights'
  figures.
- **Contracts:** the metrics trailer format and event list (extend, never redefine); "nothing
  about a project or a workspace" (`tests/test_nothing_local.py`): the trailer names no host,
  user or path; the scripts run on Windows (reading cores and memory without a platform-only
  import at the top); measuring never refuses (a failure is recorded, never a stop);
  `factory_records.py`'s copies pinned by `tests/test_modules.py`.

## Constraints

- The trailer holds numbers and a hash only: no host name, user name, path or model string.
- Reading the machine never fails close: an unreadable value is left out and recorded as such.
- The retrospective never infers a machine for an old commit.

## Open questions

- ~~Which machine is recorded: the one close runs on, or the one each step ran on? The work of a factory change (its gates and agent sessions) may run on a different machine from the one that closes it, so the steps' own rows in `runs/machine-use.jsonl` may need to record it, with close summarising them.~~ Resolved: the machine close runs on, since every factory record it reads counts only while this clone's ledger vouches for it (spec D1, R5–R6).
- ~~What goes into the class hash: cores and memory alone, or also the CPU's architecture and model, which tell two 8-core machines of very different speed apart but are closer to identifying the machine?~~ Resolved: cores, memory rounded to a power of two and the architecture, never the CPU model (spec D2, R2–R3).
- ~~Does the retrospective's per-core figure use CPU seconds, wall times cores, or both?~~ Resolved: both, each where its data exists: wall × cores for gates, CPU seconds per run for machine use (spec D3, R11).
