---
id: 476
slug: nested-check-never-waits-on-its-gate
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T15:56Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-19-31
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-19-31]
---

# 476 — A check inside an agent's session never waits on a gate that waits on that session

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**A gate waiting for cores and a builder's own `factory.py check` wait on each other until both
time out (2026-12-19-31).** On 2026-12-19, 470's builder ran `factory.py check 470` inside one of
its Bash commands. That command's hold took one slot and declared about 5.8 cores, the measured
fit every agent command now gets (`measured_cores()`, 366). 471's gate was ahead in the gate
queue, admitted by fit and needing about 5.7 cores; with the command's 5.8 counted as busy
(`_cpu_busy()`), 5.8 + 5.7 passed the machine's 10, so the gate waited for cores and, as it
waited, kept a free turn from the steps behind it (`take_plan()`'s `cause` `cpu` branch, 370 D1).
The nested check needed that turn, so it waited on the gate; the gate waited on the cores of the
command that was waiting on the check. Both sat for about 21 minutes on a near-idle machine (load
about 4 of 10, 73% of memory free), heading for `SLOT_WAIT`, and every other agent command queued
behind them waiting for cores, so every change looked stalled. Stopping 471's gate freed them at
once.

`take_plan()` already knows a nested check (`strict`, from `MACHINE_HELD` in the session's
environment): a ticket ahead claims slots for it only when its whole weight fits now, because
"the agent waiting on the check holds slots a gate ahead may wait for". But the turn a fit gate
waiting for cores keeps is taken even under `strict`, and a nested check admitted by fit counts
its own session's command hold among the cores in use (`_cpu_busy()`) and the waiting gate's
cores ahead of it (`_waiting_cores()`), so on cores it waits behind the very step that waits on
it.

## Outcome

- Under `strict`, a fit gate ahead waiting for cores keeps no turn from the nested check: the
  check takes a free turn it can use, as a ticket ahead that couldn't start claims nothing.
- A nested check's own fit doesn't count the hold of the agent command it runs inside as cores in
  use, nor wait for the cores of tickets ahead that wait, in part, on that hold; a step that isn't
  nested is admitted exactly as today, the 370 D1 turn and its cores included.
- The 2026-12-19 case, rebuilt in a test (one agent command hold declaring most of the machine's
  cores, a fit gate queued ahead waiting on `cpu`, a nested check behind it), admits the check at
  once rather than waiting out `SLOT_WAIT`, and the gate starts once the command ends.
- `scripts/factory_records.py`'s pinned copy of `take_plan()` (the hand gate's) matches.
- Tests cover each: the nested check takes the turn, a non-nested step behind the same gate still
  waits as 370 D1 says, and the nested check's fit leaves out its own session's hold.

## Adds or removes

Patches two rules for the case they missed: the 370 D1 turn and the cores counted for a nested
check. It adds no setting and no new kind of step. The measured cores an agent command declares
(about 5.8 of 10 here) make this likely whenever two changes build at once, but reweighing them
is a separate question, left out.

## Affected

- **Area:** the factory's machine slots: gate-queue admission and CPU fit.
- **Files & components:** `plugins/factory/scripts/factory.py` (`take_plan()`, `_take_place()`,
  `_slot_wait()`'s cores logic, `_cpu_busy()`, `_waiting_cores()`), `scripts/factory_records.py`
  (the pinned `take_plan()`), `tests/test_gate_queue.py`, `tests/test_machine.py`.
- **Downstream:** every factory run on a machine where more than one change builds at once;
  core's hand gate through its copy.
- **Contracts:** the pinned copies between `factory.py` and `factory_records.py`; 370 D1's turn
  for a fit gate waiting on cores; 2026-12-19-36 is removing `gate_jobs` from the same config but
  leaves these functions' signatures alone.

## Constraints

- A gate that isn't waiting on a nested check keeps the turn 370 D1 gave it: no starvation of a
  fit gate by a stream of light steps behind it.
- A step not inside an agent's session sees no change in how it is admitted.
- `MACHINE_HELD` stays a scheduling hint: an agent forging it only jumps its own check's wait.

## Open questions

- How does a nested check know which live hold is its own session's command (a token in its
  environment beside `MACHINE_HELD`, or its parent process), so it leaves out that hold alone?

## Approach

In `take_plan()`, skip the `cause` `cpu` gate's kept turn when `strict` (and in the
`factory_records.py` copy). In the nested check's fit (`_take_place()` and `_slot_wait()`'s cores
logic), leave out of `_cpu_busy()` the hold of the agent command the check runs inside, found from
what `command-run` gives the session's environment, and leave out of `_waiting_cores()` the
tickets ahead that `strict` already lets it pass. Test each piece with pure tests on `take_plan()`
and the cores functions, and one test that rebuilds the 2026-12-19 deadlock and shows the check
admitted.
