---
id: 478
slug: agent-park-loose-ends
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T15:59Z
updated: 2026-12-20
shipped: 2026-12-20
idea: [2026-12-19-33, 2026-12-19-35]
depends_on:
serves: [O3]
origin: self
---

# 478 — An agent park survives its siblings, and a parked step writes no snapshot

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**Two loose ends 468 left in the agent park (2026-12-19-33, 2026-12-19-35).** 468 parks a change
on `memory` (`PARKED: agent`, `runs/parked.md`) rather than start an agent session into memory
pressure from outside the factory, and two of its undone notes were carried forward when it
landed.

- **Autopilot snapshots a round nothing built (2026-12-19-33).** After an `agent` step that
  parked, autopilot's `build`, `fix` and `rework` steps still run their `snapshot`
  (`AUTOPILOT_STEPS` in `plugins/factory/scripts/autopilot.py`), which writes
  `build/round-<N>.files` for a round no builder has built yet. The next real build snapshots over
  it, so nothing is lost, but it is a write a parked step needn't make, and for a moment the
  round's snapshot describes a tree no builder reported on.
- **A sibling reviewer resets the park's count (2026-12-19-35).** Reviewers start together. One
  that reads no outside pressure removes the agent park a sibling just wrote (`drop_agent_park()`
  in `plugins/factory/scripts/parking.py`, as its session starts). The next `verdicts` names
  `review` with the parked role missing, and its `agent` reads memory again, so nothing is lost,
  but the park's `ATTEMPTS` starts again at 1, so the board and `status` understate how long the
  change has been waiting on memory.

## Outcome

- Under autopilot, an `agent` step that parks is followed by no `snapshot`: `build/round-<N>.files`
  is written only after a builder session that ran.
- A reviewer whose session starts leaves a park a sibling reviewer of the same round wrote; the
  park is removed only by the session of the step it stands in front of, or as stale by
  `verdicts --record`, as 468 R8 says.
- A park written again for the same step and round keeps counting: its `ATTEMPTS` is one more
  than the record it replaces, never back to 1.
- Tests cover each: autopilot's run of a parked build step writes no `.files`, two reviewers
  started together with one parked keep the park, and a re-park counts on.

## Adds or removes

Patches autopilot's step list and `drop_agent_park()`'s rule; adds nothing a person sets. No
removal underneath would do instead: the snapshot is right after a build that ran, and the park's
removal is right for the session it was written for.

## Affected

- **Area:** the factory's agent park and autopilot's loop.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`AUTOPILOT_STEPS` and the run of
  a step's commands), `plugins/factory/scripts/parking.py` (`drop_agent_park()`, the park's
  writer), `plugins/factory/scripts/factory.py` (`agent`'s park, only as far as it tells its
  caller it parked), `tests/test_factory_park.py`, `tests/test_autopilot*.py`.
- **Downstream:** autopilot runs, and the board's and `status`'s park line.
- **Contracts:** 468's park rules (`parking.py`'s docstring); autopilot runs only `RUN_STEPS`-pinned
  commands. 475 edits `_gate_step()`'s removal of a park (its R7) beside this; this change
  doesn't touch it.

## Constraints

- A park still never outlives the pressure: the step it stands in front of removes it when its
  session starts, and `verdicts --record` removes one that has gone stale.
- No new command in autopilot's step list beyond what the step already runs.

## Open questions

- Does `agent`'s JSON already say it parked (so autopilot can skip the snapshot from it), or does
  the step read `runs/parked.md` after the agent call?

## Approach

In autopilot, run a step's `snapshot` only when its `agent` call didn't park (from `agent`'s
output, or `runs/parked.md` read after it). In `drop_agent_park()`, take the starting session's
step and role, and remove an agent park only when it stands in front of that session's own step
(a review park names its role); when an agent parks again on the same step and round, write
`ATTEMPTS` one past the record it replaces. Test each with the existing park and autopilot
fixtures.
