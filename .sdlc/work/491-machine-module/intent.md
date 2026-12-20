---
id: 491
slug: machine-module
tier: 2
impact: none
stage: shipped
created: 2026-12-20
opened: 2026-12-20T08:09Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-12
depends_on:
serves: [O5]
origin: self
---

# 491 — Move the factory's machine slot and admission code into its own module

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`plugins/factory/scripts/factory.py` grew from 10,784 to 15,285 lines over the last
retrospective's window, and is 15,611 now. 14 of the last 30 changes touched it. Blame puts 18
later changes on 355-machine-budget's lines and 15 on 359-board-machine-waits'. The machine code
(355 to 475) is the largest single subject left in the file:

- the slot locks and the gate queue: `_slot_dir()`, `_try_lock()`, tickets, `queue_order()`,
  `take_plan()`, `machine_slots()`;
- the holds and the readings: `read_hold()`, `_take_hold()`, `MACHINE_READING`, the machine
  history and `measured_cores()`, `fit_weight()`;
- memory and CPU pressure: `memory_pressure()`, `memory_figures()`, `outside_pressure()`,
  `cpu_reading()`;
- the busy locks (`_busy()`) and each command's own slots (`command_slots()`).

That is about 1,600 lines, from around line 6376 to 7980, plus `_machine()`, `machine_of()` and
`step_weight()` near the top and `command_slots()` near 10953. Every reviewer of a change to any
part of `factory.py` reads around it, and a rule there is easy to miss beside the rest (the review
doc's escapes). The evidence, autopilot, parking and holding code has already moved out this way
(292, 293, 312, 338): `factory.py` loads each module by path and binds it to a live view of its own
names, and `tests/test_modules.py` holds the line between them.

## Outcome

- The machine code lives in `plugins/factory/scripts/machine.py`, loaded and bound as `parking.py`
  and `holding.py` are, with a docstring that states its rules: slots, weights, the queue's order,
  holds, readings and pressure.
- `factory.py` is about 1,600 lines shorter, and no behaviour changes: every test passes as it was,
  `tests/test_machine*.py` included, with only how they reach a name changed where that has to.
- `tests/test_modules.py` holds the new line: a function lives in `machine.py` only when it is the
  machine's or only code there calls it.
- Every copy core keeps of the factory's machine files (`HOLD_NAME`, `MACHINE_READING`,
  `BUSY_GLOB`, the ticket and urgent names) still pins against what it copies.

## Adds or removes

It adds one module and moves code into it; it removes nothing a host or a person sees. Removing
code instead would not do: each part is in use (the gate queue, the board's machine strip,
`status`'s `Machine` line, the agents' per-command slots).

## Affected

- **Area:** the factory's scripts.
- **Files & components:** `plugins/factory/scripts/factory.py`, a new `plugins/factory/scripts/
  machine.py`, `tests/test_modules.py`, the machine tests that reach names through `factory`,
  `AGENTS.md`'s factory paragraph and the factory README where they say where a function lives.
- **Downstream:** `landing.py`, `autopilot.py`, `parking.py` and `holding.py`, which call machine
  code through their binding to `factory`; `scripts/sdlc.py`, `scripts/board.py` and
  `scripts/factory_records.py`, which keep pinned copies of the machine's file names.
- **Contracts:** modules loaded by path, never imported (`AGENTS.md`); core's copies pinned by
  `tests/test_modules.py`; the scripts run on Windows (no platform module imported at the top).

## Constraints

- No behaviour change: a pure move, every name `factory.py`'s other modules or tests reach still
  reachable as `factory.<name>`, so a test's stand-in reaches it.
- The constants, regexes and paths core's copies pin against stay where the pins look, or the pins
  move with them in the same change.
- No `[review] sensitive` path is touched: `landing.py` and `autopilot.py` are only read, not
  edited, unless a call there must change, which the spec names.

## Open questions

- ~~Which names stay in `factory.py` because other code calls them too: `_try_lock()`, `_unlock()`
  and `_write_atomic()` serve the train and run locks as well, `child_env()` and `_run_check()`
  run host commands, and the busy locks serve `status`?~~ Resolved: the spec's R2 names each one
  that stays (`MACHINE_STAYS`).
- ~~Does `command_slots()`, the agents' per-command slots, move with the rest, or stay beside
  `agent`, which is its one caller?~~ Resolved: it stays beside `agent` (spec R2).
- ~~Do the memory and CPU readings form one module with the slots, or a second one of their own?~~
  Resolved: one module, `machine_pool.py`, since `machine_slots()` reads them inside its wait.
