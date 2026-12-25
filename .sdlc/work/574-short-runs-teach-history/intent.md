---
id: 574
slug: short-runs-teach-history
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T11:54Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-20
depends_on:
serves: [O5]
origin: self
---

# 574 — A short run that ran teaches the machine history

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`accept` and `precheck` hold a gate's share of the machine pool by fixed weight (`step_weight()`,
`GATE_SHARE` 3/4: 13 of 18 slots here), and wait until 13 are free, though this repo's acceptance
checks are greps that ran in 0.0 s each on 2026-12-25 (561's six, 570's nine). Measured fit
(`fit_weight()`, 366) would admit them at their cores, but it never applies: `machine_pool`'s
recorder (`_use_end()`) adds a `MACHINE_HISTORY` row only for a block that held
`HISTORY_MIN_WALL` (2.0 s) or longer, so that day's history held no row for either step, and
`measured_cores()` needs `HISTORY_MIN` (5). The cheaper a host's checks, the less the pool learns
of them.

The floor is deliberate (375): "a command that never started or failed at once would pull its
step's measure, and so its fit weight, down to 1." That reason still holds for a block where
nothing ran.

## Outcome

- A held block shorter than `HISTORY_MIN_WALL` adds its `MACHINE_HISTORY` row, its cores as
  measured, when its step says its work ran to its end: for `accept` and `precheck`, every check
  ran and gave an exit (passed or failed), none held as not read-only, skipped or timed out.
- A short block whose step says nothing ran, or that raised, adds nothing, as 375 meant; every
  other step's short block is recorded as today, which is not at all.
- After `HISTORY_MIN` such runs, `accept` and `precheck` are admitted by measured fit, at 1 slot for
  checks like this repo's, instead of 13.
- **Moves O5:** a landing's and a round's acceptance checks stop reserving most of the pool for
  seconds, so builders, reviewers and gates waiting on slots start sooner.

## Adds or removes

It adds one fact to the recorder's input: whether the block's work ran to its end, said by the step
that held it. No weight, key, step kind or host setting. Removing the floor instead was turned down:
it would bring back 375's problem for a block where nothing ran.

## Affected

- **Area:** the factory's machine pool.
- **Files & components:** `plugins/factory/scripts/machine_pool.py` (`machine_slots()`,
  `_use_end()`), the `accept` and `precheck` callers (`cmd_accept()` in `factory.py`,
  `cmd_precheck()` in `landing.py`), `tests/` for the pool.
- **Downstream:** admission of `accept` and `precheck` in every host using the factory.
- **Contracts:** `MACHINE_HISTORY`'s row shape stays as it is (`step`, `level`, `cores`, `at`, and
  `size` when given); `run_records.py` keeps the pure rules (`step_weight()`, `measured_cores()`
  readers) unchanged.

## Constraints

- A row is written only for a block that ran to its end, so an `accept` whose checks were all held
  or never started still teaches nothing.
- Measuring never stops a step nor masks what it raised (`_use_end()`'s rule).
- No new config key; `HISTORY_MIN_WALL` keeps its value and meaning for every block not marked as
  having run.

## Open questions

- Should other steps mark their short blocks too, an agent's command that ran to its exit among
  them? This change marks only `accept` and `precheck`; the rest can follow once the history shows
  they need it.

## Approach

Let a step tell `machine_slots()` that its work ran to its end, as a mark on the held block (a field
the caller sets on what the block yields, or a keyword the caller passes back), read by `_use_end()`:
with the mark, a block under `HISTORY_MIN_WALL` adds its row; without it, the floor holds as today.
`cmd_accept()` and `cmd_precheck()` set the mark once every check ran and gave an exit, and not when
a check was held, skipped or timed out or none ran. Tests: a short marked `accept` block adds a row;
a short unmarked one, a short one that raised and one whose checks were all held add none; five
marked rows make `measured_cores()` read and `fit_weight()` admit it below its fixed weight.
