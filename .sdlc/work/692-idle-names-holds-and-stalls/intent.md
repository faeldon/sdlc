---
id: 692
slug: idle-names-holds-and-stalls
tier: 1
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T12:51Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-18
depends_on:
serves: [O3, O4]
origin: self
---

# 692 — Idle time names its holds and its stalls

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Idle is 29% of a factory change's lead time (n 140), and 69% of it has no named cause (n 139),
about a fifth of all lead time. The retrospective of 2026-12-30 could only say "the rest", so it
couldn't name what to change.

The records already say what most of it was. Reading the runs of 135 changes closed since
2026-12-24, whose lines add up to 8,824 minutes of `idle_rest`:

- **Holds, about 4,060 minutes over 12 changes.** A change approved with "yes, build once X lands"
  waits between its spec and its build. `runs/held.md` has the start (`SINCE:`) and the end
  (`RELEASED:`), and `idle_split()` reads neither.
- **Stalls, about 4,300 minutes over 16 gaps of half an hour or more.** One agent's run ended, the
  next step was owed, and nothing took it, for up to ten and a half hours. Several start and end
  together across changes, as when a session stops overnight. `runs/costs.jsonl` has both ends.
- **Ordinary handoffs, under 400 minutes over more than 450 gaps**, each of ten minutes or less.

A hold is the person's own choice of order, and a stall is time nobody chose to spend. They need
different answers, and today they are one number.

## Outcome

- For a factory change, close's `Sdlc-Lead` line splits `idle` by two more causes: `idle_hold`, the
  time it was held on another change, and `idle_stall`, the time a step was owed and nothing took
  it. The `idle_*` fields still add up to `idle` exactly.
- On the same 135 changes, the new split leaves less than a quarter of today's `idle_rest` in
  `rest`.
- The retrospective's "Idle by cause" sentence and its table of shares name both, each with the
  count of changes behind it.
- A `Close` commit from before this change reads as it does today: still split by the causes it
  carries, and never as a hold or a stall of 0.
- **Moves O3:** the next retrospective can say how much of a change's waiting is a chosen order and
  how much is a session that stopped, before anything is tuned to shorten either.
- **Moves O4:** a direction goal about lead time can cite a named cause, not "the rest".

## Adds or removes

Adds two causes to a list that has seven, in the shape 518 used for a ready change's wait. It adds
no record: both are read from files the factory already writes. Removing the split instead would
lose the only figure that says where a third of lead time goes, and folding holds and stalls into
one cause would hide the difference that matters.

## Affected

- **Area:** the change metrics close writes, and the retrospective that reads them.
- **Files & components:** `scripts/metrics.py` (`IDLE_CAUSES`, `idle_split()`, the module's
  docstring), `scripts/run_records.py` (`idle_waits()`, and reading a hold's span),
  `scripts/closing.py` (`_idle_split()`), `scripts/retro.py` (`IDLE_NAMES`), `docs/REFERENCE.md`
  (*Metrics*), and their tests.
- **Downstream:** the retrospective, its report and `/sdlc:setup tune`, all through
  `metrics.IDLE_CAUSES`.
- **Contracts:** the trailer format in `scripts/metrics.py`'s docstring, extended and never
  redefined; measuring never refuses.

## Constraints

- On the same records, every cause there today keeps the seconds it has now. The two new ones only
  take from what those leave.
- An instant is counted once.
- A hold or stall that can't be read leaves its own field out, never 0, and never fails a close.
- `metrics.py` and `run_records.py` stay pure: no subprocess and no import of `sdlc.py`.
- Numbers and names only on the trailer. Which change was waited on is not written.

## Open questions

None.

## Approach

Follow 518's late causes for `ready_wait` (`READY_LATE`): claimed after every cause there today, on
instants none of the timed ones took, and capped at what is left.

- **`hold`:** from `runs/held.md`'s `SINCE:` to its `RELEASED:`. A hold with no `RELEASED:`, a plain
  one, runs to the start of the next recorded run. No file, or no readable `SINCE:`, gives no field.
- **`stall`:** each gap between recorded runs, up to ready, that is still longer than
  `STALL_MINUTES` (ten minutes, what the board and `status` already call stalled) once the holds,
  the other timed causes and the gate and check spans in `runs/machine-use.jsonl` are taken out.
  A gap that passes counts whole, less those spans. A shorter one stays in `rest`: it is the
  ordinary handoff from one step to the next. With no readable run times there is no field.
- `hold` comes before `stall`, so a held change is never also a stalled one, and `rest` stays last.
- `retro.py` names them "held on another change" and "a step nothing took". `IDLE_SPLIT` doesn't
  change, so older lines are still read as split, and each new share is taken over the lines that
  carry it.
- Tests cover a released hold, a plain one, a hold with no `SINCE:`, a gap on each side of ten
  minutes, a gap filled by a gate, a hold and a stall in one change, unreadable records, and that a
  fixture's existing causes keep their seconds. Name in REFERENCE.md what a stall can't say: whether
  the session was closed, asleep or out of its usage limit.
- The 135-change figure in the Outcome is checked once by the builder over this repo's history and
  reported, not kept as a test.
