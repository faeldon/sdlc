---
id: 360
slug: measure-step-cores
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T13:42Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-19
depends_on:
serves: [O4]
origin: self
---

# 360 — Measure the cores and memory each heavy factory step uses

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Measure the cores and memory each heavy factory step actually uses. Since 355, every heavy step (a
gate, `check`, `precheck`, `accept`, an agent session) takes a fixed weight of the base branch's
`[machine] slots` (`step_weight()` in `plugins/factory/scripts/factory.py`): a gate three quarters
of the pool, an agent session one slot, a UI reviewer two. Those weights are guesses, and nothing
checks them against what a step really uses.

In a run of three builds and a landing on a 10-core machine they were wrong both ways: a 7-slot
gate running alone held the load average at 20–35, and the load reached 82 with nothing queued
for slots, while gates waited 5–8 minutes behind slots that agent sessions held. 359 now records
how long each step *waited* and why (`runs/machine-waits.jsonl`, read through
`scripts/factory_records.py`'s `machine_waits()`), but not what a step *used* once it ran. So
neither the board, close's `Sdlc-*` trailers nor the retrospective can tell a host whether its
pool and weights fit its own load, and any host whose profile differs (a memory-bound build, a
single-threaded check, heavy agents) has no evidence to size `[machine] slots` by.

## Outcome

- When a heavy step's process ends, `factory.py` records what it used: its children's CPU time
  (user + system) over its wall time, which is the cores it used, and their peak memory, read from
  the operating system's own accounting of the step's children (`getrusage(RUSAGE_CHILDREN)`, its
  difference across the step), in the change's folder, with the step's kind, its weight and the
  slots it held, in the factory's record shape, read through `scripts/factory_records.py`.
- Every kind is measured: a round's gate, a landing's gate and build, `check`, `precheck`,
  `accept`, and an agent session, whose measure covers the session and the commands it ran.
- Close counts it per change as `Sdlc-*` trailer fields, extending the metrics contract, never
  redefining it; the retrospective reports, per kind of step, the cores and memory used against the
  share it was given (`SDLC_CPUS`) and the weight it held, so a host can see which kinds use more
  or less than they hold.
- Where the platform has no such accounting (Windows), nothing is recorded and nothing fails:
  measuring never refuses a step, as close's measuring never refuses.
- **Moves O4:** sizing `[machine] slots` and the step weights rests on what each kind of step
  measured on this host, not on a guess.

## Affected

- **Area:** the factory's machine budget and its records; close's metrics; the retrospective.
- **Files & components:** `plugins/factory/scripts/factory.py` (`machine_slots()` and the steps
  that hold slots, `_run_check()`, `_claude()`), `scripts/factory_records.py` (its copy of the
  record and a reader), `scripts/closing.py`, `scripts/metrics.py`, `scripts/retro.py`, their
  tests, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- **Downstream:** close's `Sdlc-*` trailers, which the retrospective and every later release read
  from history; the next seed, 2026-12-13-21, which would admit steps by these measures.
- **Contracts:** the metrics trailer format (extend, never redefine); core reads a run's files
  only through `factory_records.py`, its copies pinned by `tests/test_modules.py`; no module that
  exists on one platform is imported at the top of a script (`resource` is POSIX only); a record
  is read as a verdict only while the ledger vouches for it, though this one is a measure, not a
  verdict.

## Constraints

- Measuring adds no wait and no lock to a step, and changes no admission: the weights stay as they
  are. Using the measures to admit steps is 2026-12-13-21's, not this change's.
- A step that fails or times out is still measured where its process ended.
- The board, `status` and the retrospective stay read-only.

## Open questions

- ~~Is a new record file better, or a field on each `runs/machine-waits.jsonl` row?~~ Resolved: a
  new file, `runs/machine-use.jsonl` (spec R1), since use rows in the wait file would read as
  `unknown` waits and skew close's splits.
- ~~Is `RUSAGE_CHILDREN`'s peak memory a fair measure for a step spread across many workers?~~
  Resolved: recorded as the largest single process's peak, never summed, null when the step didn't
  raise it; CPU is the main measure (spec R2).
- ~~Does an agent session's measure need splitting into the `claude` process's own time and its
  commands'?~~ Resolved: not in this change; per-command accounting is 2026-12-13-20's.
