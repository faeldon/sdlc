---
id: 729
slug: autopilot-keeps-to-its-budget-and-ends-cleanly
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T15:08Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-51, 2026-12-30-52, 2026-12-30-53, 2026-12-30-54]
depends_on:
serves: [O6]  # proposed from 2026-12-30-51: O6 (Trusted autonomy)
origin: self  # proposed from 2026-12-30-51
fixes: [2026-12-30-51, 2026-12-30-52, 2026-12-30-53, 2026-12-30-54]
---

# 729 — Autopilot keeps to its budget while landing, waits for other trains, and can be ended after a crash

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The person approves an autopilot run by its bounds: a dollar cap, hours and two risk budgets. Around
a landing, those bounds and the off switch don't hold. Each of these was reproduced on today's code,
and all four date from 216:

- **The dollar cap forgets landed changes (2026-12-30-51).** `run_usd()` adds up each change's cost
  from its folder in its worktree, and a close removes both. With a $20 cap, two changes costing $15
  each both landed. The summary, and the board's own copy of the sum, are too low as well.
- **A train already landing can't be stopped by the run (2026-12-30-52).** While only `train --run` is
  running, the loop waits with no timeout, so it reads neither the budgets nor the cancel file until
  the train ends. 216's spec says both stop a train between steps (R16, R27).
- **A train already under way holds the whole batch (2026-12-30-53).** `train --begin` refuses, and
  every ready change is held for the rest of the run. That includes the run's own train after a crash,
  which a rerun should resume.
- **A crashed run can't be ended (2026-12-30-54).** `--begin` refuses and says `--cancel` ends the old
  run. `--cancel` refuses because no loop is running.

- **Moves O6:** an unattended run spends no more than was approved, but for the step in flight, and
  its off switch works at every stage.

## Outcome

- A landed change's cost, its landing agents' included, stays in the run's total. The cap, the
  summary and the board all count it.
- When a budget, the dollars or the hours run out, or the person cancels, a train under way stops
  after its step in flight. Its unlanded changes stay at `stage: test`, and the summary gives the real
  reason.
- A train that isn't the run's own holds no change. The run waits while that train is moving. If it is
  standing still, the run ends once it has nothing else to do, and names the train.
- A rerun after a crash goes on with its own train, and counts a change that landed in the meantime as
  landed.
- `autopilot --cancel` ends a crashed run, and names any train that run left. `--begin` then works.
- Each of these has a test that fails on today's code, and `./check.sh` passes.

## Adds or removes

It adds one figure to each change in the run's state, its last known cost, and one line to the
preview. It adds no config key and no command. Removing the dollar cap instead would leave an
unattended run with nothing that limits its spending directly.

## Affected

- **Area:** the factory's autopilot.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`run_usd()`, `_run_loop()`,
  `starts()`, `land_batch()`, `train_ran()`, `apply_landing()`, `end_reason()`, `preview()`,
  `cmd_autopilot()`), `scripts/board.py` (`_autopilot_running()`), the factory README's *Autopilot*,
  the autopilot skill's text on `--cancel`, `tests/test_autopilot.py`, `tests/test_modules.py`,
  `tests/test_land_pr.py`.
- **Downstream:** a host that turned autopilot on. A run may now stop earlier than it did, since it
  counts what it spent.
- **Contracts:** autopilot's calls are never the person's; a proposed train is left under way at the
  run's end (555); `autopilot --cancel` runs with no prompt, so it still starts, stops or lands
  nothing itself.

## Constraints

- A run whose state was written before this change still loads, resumes and sums up.
- No new way to land: every landing still goes through `train`.

## Open questions

## Approach

**Cost.** Each pass of the loop keeps every change's cost, as last read, in its entry in the run's
state. When a change lands, its cost is read once more from its own commit's `runs/costs.jsonl`, which
holds its landing agents' runs too, and the higher figure is kept. `run_usd()` uses the kept figure
when the folder is gone, and `_autopilot_running()` does the same, so the test that pins the two
(`test_the_bands_figures_are_autopilots`) gains a landed change.

**Stopping a train.** While a train runs, the loop wakes at least every `PARK_SLICE` seconds and reads
the cancel file and `spent()`. On either it sends `train --cancel`, once. A budget's stop isn't the
person's cancel: it doesn't set `state["cancel"]`, builds in flight go on to `stage: test` as R27 says,
and both the run's reason and each unlanded change's name the budget. Where the base lands through
pull requests, a train with a change already proposed is left under way, as at a run's end, never
stopped with `train --stop`. Once a budget is spent, the loop doesn't run that train again.

**A train already there.** Before it lands a batch, the loop reads the train's state. A train is the
run's own when it was begun by autopilot and every change in it is one this run opened.

- **Its own, with no loop running:** run any acceptance checks still due, as after `--begin`, then
  `train --run`.
- **Its own or another's, with a loop running:** begin nothing, leave the changes `ready`, and look
  again on a later pass. With nothing else to do, sleep as for a parked change.
- **Another's, standing still:** begin nothing, and leave the changes `ready`. With nothing else to
  do, end the run, naming the train and `/sdlc-factory:land` as the way on.

Before that, a `ready` change whose `Close` commit is already on the base branch is placed `landed`.
`--preview` warns when a train is under way, while the person is still there to finish it.

**Ending a crashed run.** With no loop holding the lock and a state with no end, `--cancel` takes the
lock and ends the run through `end_run()`, as a cancelled one, which writes the summary. It doesn't
touch a train the run left. It names it with the two ways on, `/sdlc-factory:land` and
`train --stop`. With no unfinished run it refuses as now.

**Tests,** in `tests/test_autopilot.py` unless named above: two landed changes reach the cap; a cap,
an hour limit and a cancel each reached mid-train send one `train --cancel`, with the right reason; a
proposed train is left alone; each of the three cases of a train already there; a change that landed
during a crash; `--cancel` on a dead run, then `--begin`. The README's *Autopilot* and the skill say
what changed.
