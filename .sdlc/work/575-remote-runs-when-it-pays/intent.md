---
id: 575
slug: remote-runs-when-it-pays
tier: 2
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T11:57Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-25-21
depends_on: [572]
serves: [O5]
origin: self
---

# 575 — A remote runs only when it pays

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A step whose base branch names a remote form (`round_remote` today, `land_remote` and
`bisect_remote` from 572) always tries the remote first (`cmd_gate()`, 567), and falls back here
only on its exit 75. The remote has a fixed cost before any test runs: on 2026-12-25 (the gate
mirror's run 51776479223) about 10 s queued, 25-35 s of setup per shard (checkout, setup-uv, uv
sync, a playwright install of 15-25 s), and about 30 s here to push the scratch commit, poll and run
the validates, so about 1-1.5 minutes. A step that runs here in less than about twice that is
slower remote than local, and holds its agent slot the whole time. In the person's words: a job
that will likely run in "less than 2 times the setup cost to run it should run locally. So it's not
just a fallback, it's also an optimization when your tests or your executions will likely fall below
the setup time."

This repo's gates all run minutes (full `./check.sh` 566-806 s, `round_check` 615 s, remote round
gates 430-463 s), so today the rule would keep every one remote; it pays for a host whose suite, or
a narrowed round, runs in a minute or two.

## Outcome

- A step with a remote key runs here instead, on its usual local command and share, when its
  measured local time is under twice the remote's measured overhead; otherwise the remote runs
  first, as today, falling back on 75.
- Both sides are facts the factory records: the step's local time from its own past runs, and the
  remote's overhead from its own past runs. With too few of either, the remote runs, as today.
- The attempt says which way the rule went and why, with both figures, so a gate record shows it
  was the rule and not a 75 that kept it here.
- No new switch: a remote key's presence stays each step type's on/off (`round_remote` for round
  and patch rounds, `land_remote`, `bisect_remote`), and acceptance checks get no remote key.
- **Moves O5:** a short gate stops paying a minute and a half of remote setup, and stops holding a
  slot while it waits.

## Adds or removes

It adds a decision before the remote, read from figures already measured or measured once beside
each remote run. A per-type on/off setting (full checks, bisection, round checks, patch checks,
acceptance checks) was proposed and turned down: each remote key already is that switch. A fixed
threshold in config was not proposed: the rule's inputs are measured, its one constant (twice the
overhead) is the person's.

## Affected

- **Area:** the factory's gates.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_gate()`, its remote path),
  `tests/remote_gate.py` (what a remote run reports of its own overhead), the gate record's lines,
  `tests/test_factory_gate.py`, `plugins/factory/README.md` and `docs/REFERENCE.md` where they say
  a remote runs first.
- **Downstream:** every host that sets a remote key; the retrospective's gate times, which keep
  remote and local apart.
- **Contracts:** what `round_remote`, `land_remote` and `bisect_remote` mean changes from "runs
  first" to "runs first when it pays", a change to an existing key's meaning, so Tier 2. The gate
  record's existing lines keep their places (572's `Remote:` line included).

## Constraints

- Never slower than today for a step with no history: no figures, the remote runs.
- The rule reads facts only, and never a guess of a step's size from its diff.
- A step the rule keeps here holds its local share, as a fallback does today.

## Open questions

- ~~Where is a step's local time read: the gate records' `Seconds:` by scope, or a wall time added to
  `MACHINE_HISTORY`'s rows (which keep cores, not wall), and which percentile?~~ Resolved: a
  `seconds` field on `MACHINE_HISTORY`'s rows, by step, level and scope, at the 90th percentile
  (spec R4, R5).
- ~~How is the remote's overhead measured: from the run's job steps before the tests start (as read
  through the tracker), or as the remote's total less its tests' own time, recorded by
  `tests/remote_gate.py` on each run?~~ Resolved: the remote's total by the factory's clock, less
  the check time `tests/remote_gate.py` reports; no tracker read (spec R6, R7).
- ~~Is a round's local time read for its scope alone, since a narrowed `round_check` can run far
  shorter than the full one?~~ Resolved: yes, `round`, `full` and `bisect` kept apart (spec R4).
- ~~What does the record say when the rule keeps a step here: a `why` naming the rule and both
  figures, and no `Remote:` line?~~ Resolved: a `Weighed:` line before `Remote:`, a `why`, and no
  `Remote:` line when kept here (spec R8).
