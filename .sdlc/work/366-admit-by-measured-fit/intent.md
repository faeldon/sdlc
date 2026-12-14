---
id: 366
slug: admit-by-measured-fit
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T15:16Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-13-21
depends_on: [363]
serves: [O5]
origin: self
---

# 366 — Admit heavy factory steps by measured fit instead of fixed weights

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every heavy factory step (a gate, `check`, `precheck`, `accept`, an agent session) takes a fixed
weight of the base branch's `[machine] slots` before it starts (`step_weight()`,
`machine_slots()` in `plugins/factory/scripts/factory.py`): a gate 7 of 10, an agent 1, a UI
agent 2. The weights are guesses, the same on every machine and for every host, and admission
reads no CPU at all: the only live reading is memory pressure (`memory_pressure()`: macOS's
level, Linux's PSI or meminfo). So a machine can be far past its cores while the pool says there
is room (load reached 82 on 10 cores with nothing queued), and far under them while a gate waits
for slots that steps doing nothing hold.

360 now measures what each step actually uses: each heavy step writes a row of the cores and
memory it used to `runs/machine-use.jsonl`, by kind, and the `Close` commit carries the totals.
Admission doesn't read any of it yet.

## Outcome

- A heavy step starts when the cores in use now plus what its kind has measured fit under a
  target near the machine's core count, with no memory pressure, and waits otherwise, in the gate
  queue's order as today.
- CPU is read live: Linux's `/proc/pressure/cpu` where it exists, else the load average, beside
  the memory reading `machine_slots()` already makes.
- `[machine] slots` stays an upper bound, and fixed weights stay the fallback for a kind with no
  measured history, a platform with no reading, or a reading that fails, so nothing waits
  forever and nothing runs unbounded.
- The board's machine strip and `status` say which way a step was admitted (measured fit or
  fixed weight).
- **Moves O5:** a factory run uses the host's machine without starving it, and stops
  serialising steps that would fit.

## Affected

- **Area:** the factory's machine budget.
- **Files & components:** `machine_slots()`, `step_weight()`, `memory_pressure()` and the
  queue (`take_plan()`, `queue_order()`) in `plugins/factory/scripts/factory.py`; the reader of
  `runs/machine-use.jsonl` 360 added; core's readers of the slot files and `MACHINE_READING`
  (`machine_use()` for the board's strip, `_hand_slot()` for the hand gate) in `scripts/sdlc.py`
  and `scripts/board.py`; `plugins/factory/README.md`'s `[machine]` section; `docs/REFERENCE.md`;
  tests in `tests/test_machine.py`.
- **Downstream:** every gate, agent and acceptance run the factory starts, the hand gate's share,
  and `SDLC_CPUS`, which a step is told.
- **Contracts:** core reads the factory's machine files with pinned copies of its parsing
  (`tests/test_modules.py`); the gate queue's order; the scripts run on Windows (no top-level
  platform import, `/proc` read only where it exists); `[machine]` read from the base branch only.

## Constraints

- A step must never wait forever: a reading that fails or a history that's missing falls back to
  the fixed weight, never to "no room".
- No subprocess per admission check beyond what `memory_pressure()` already runs.
- 363 (agent-command-slots) changes what an agent holds; this change decides how any hold is
  admitted. Whichever lands second builds on the other.

## Open questions

- ~~What "what its kind measured" is: the median of the last N rows, a high percentile, or the
  peak, and how many rows before history counts?~~ Resolved: the 90th percentile (nearest rank) of the last 20 runs of the same step and level, counted from 5 (spec R1).
- ~~The target: the core count, a fraction of it, or a `[machine]` key with a default?~~ Resolved: the usable core count, a plugin constant with no new key (spec R2, R6).
- ~~Where history lives: each change's `runs/machine-use.jsonl` read across open changes, a ledger
  in the git common dir, or the `Sdlc-Use` trailers on `main`?~~ Resolved: a new `sdlc-factory-machine-history.jsonl` in the git common dir, appended by `_use_end()` (spec R4).
- ~~Does a step admitted by fit still take slots from `[machine] slots`, so the cap and the
  hand gate's ticket keep working unchanged?~~ Resolved: yes; its fit weight, capped at the fixed weight, goes through the unchanged queue (spec R2, R6, R14).
