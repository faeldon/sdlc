---
id: 343
slug: idle-and-rest-causes
tier: 2
impact: minor
stage: shipped
created: 2026-12-12
opened: 2026-12-12T00:47Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-9
depends_on:
serves: [O4]
origin: self
---

# 343 — A factory change's idle time and ready wait are split by named cause

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The 2026-12-11 retrospective's Speed insight found that idle is 0.56 of a factory change's lead
time (n 46), the largest part by far. Of the ready wait (0.13), 0.95 is `wait_rest`, which no
cause covers (n 23). The figures can't say whether that time is overnight gaps, waits on the person
(a decision, a look, the build's or the landing's question), a gate slot, or a step the factory
could take itself, so the retrospective couldn't name the lever (seed 2026-12-11-9).

`metrics.lead_time()` gives `idle` as the span from the first agent to ready less the agents'
union, with nothing finer. `metrics.ready_split()` (308) already names `checks`, `asked`, `train`
and `slot` for the ready wait, and `closing._ready_split()` reads each from its record, but 95% is
still left in `rest`.

## Outcome

- Close's `Sdlc-Lead` line, for a factory change with the records to say it, splits `idle` into
  named causes, as `ready_wait` is split today: at least the person's waits (a blocking decision,
  a look or a question naming the change), gate time and its slot wait, and a remainder. The parts
  sum to `idle` exactly.
- The ready wait's `rest` shrinks because a cause the records already show is now named. The new
  cause's records are ones the factory already writes, or that it starts to write in this change.
- `retro` shows each new cause's share beside `ready_causes`, so the next retrospective can say
  which part of idle is the person's, the gate's, or the factory's own.
- A `Close` commit without the new fields reads as unsplit, never as 0, exactly as an unsplit
  `ready_wait` does today.

## Affected

- **Area:** measuring at close, and the retrospective's Speed band
- **Files & components:** `scripts/metrics.py` (`lead_time()`, `ready_split()`, `READY_CAUSES`, the
  trailer's docstring contract), `scripts/closing.py` (`_lead_line()`, `_ready_split()`),
  `scripts/factory_records.py` (what a run's records say about waits), `scripts/retro.py` (the
  lead band and `ready_causes`), possibly `plugins/factory/scripts/factory.py` if a wait isn't
  recorded yet, `docs/REFERENCE.md` (*Metrics*), tests
- **Downstream:** every host's `Close` commits from here on, and every retrospective that reads
  them, the host repos' figures included
- **Contracts:** the `Sdlc-*` trailer format (extend, never redefine: the new fields go beside the
  old ones, and `idle` keeps its meaning); `LEAD_PARTS` must not hold the new fields, so the
  shares count `idle` once; `closing.py` is `[review] sensitive`; measuring never refuses;
  `factory_records.py` stays pure and its copies of `factory.py`'s parsing stay pinned

## Constraints

- `idle=` and `ready_wait=` keep their values and meaning, and an older `Close` commit reads as it
  did.
- Close writes all of a split's fields or none.
- A cause is only counted from a record. Clock time alone (overnight, say) is a named remainder,
  never a guess at what the person was doing.

## Open questions

- ~~Which causes can the records already time for idle: the `answer` events' waits, the gate
  attempts' `waited` and `seconds`, a park, a hold?~~ Resolved: `decide` (the gap before a
  `decided`, `direct` or `reask` run), `asked` (the `answer` events), and the round gates' `gate` and
  `slot`; a park can't be timed and a hold is `queued` time (spec R1, R3).
- ~~Is "outside working hours" a cause worth naming from the clock alone, or only a remainder?~~
  Resolved: only a remainder, never guessed from the clock.
- ~~Do the new idle fields go on `Sdlc-Lead` or on a line of their own?~~ Resolved: on
  `Sdlc-Lead`, right after `idle=` (spec R2).
