---
id: 359
slug: board-machine-waits
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T10:18Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-8
depends_on:
serves: [O4, O6]
origin: self
---

# 359 — Show on the board when and why a change waits for the machine

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Show on the board when and why a change is waiting for the machine, and keep it for the
retrospective. While several changes build at once I want to watch contention as it happens. Since
355, every heavy step (a gate, `check`, `precheck`, `accept`, an agent session) takes its weight of
the base branch's `[machine] slots` through `machine_slots()` in `plugins/factory/scripts/factory.py`,
and waits for memory when the machine reports pressure; but what the person can see of it is thin:

- The board's gate-queue strip (`gateQueue()` in `scripts/board.html`, from `sdlc.gate_queue()`)
  lists each waiting step's kind, weight, level and wait, but a change's own card says nothing of
  it, and nothing says *why* it waits: its slots full, or its slots free and memory short (the
  `MemoryWaitExpired` path). That reason is only printed to the waiting step's own output.
- Nothing shows the budget in use: how many of the slots are taken, by which kind of step, or the
  memory reading the last wait decided on.
- A park on a host resource (`runs/parked.md`) and a wait for the machine look alike from the
  board, though one is the host's and the other the plugin's.
- Only a gate records its slot wait (`Waited:` in `build/round-<N>.gate.md` and the hand gate's
  record). An agent session's, `precheck`'s and `accept`'s waits are lost, and none records its
  cause, so close's `ready_wait` and `idle` splits (`_ready_split()`, `_idle_split()` in
  `scripts/closing.py`) and the retrospective can't count time lost to the machine per change or
  per kind of step, or say whether the pool is too small or too large.

## Outcome

- Each card on the board says when its change's next step is waiting for machine slots: its place
  in the queue, the kind of step, since when, and why (`slots full` or `memory pressure`).
- The board's band shows the budget in use: slots taken out of the pool, by kind of step, and the
  memory reading the last wait decided on.
- A park on a host resource stays shown apart from a wait for the machine, in its own words.
- Each wait for the machine, by any heavy step, is recorded in the change's folder with its kind of
  step, cause and length, in the factory's record shape, read through `scripts/factory_records.py`.
- Close's `ready_wait` and `idle` splits count those waits by cause, and the retrospective reports
  time lost to the machine per change and per kind of step, and whether waits for slots or for
  memory dominate.
- The board, `status` and the retrospective stay read-only: nothing they add writes a file or takes
  a lock.
- **Moves O4:** the retrospective gets evidence for sizing `[machine] slots`, not a guess.
- **Moves O6:** a person away from the terminal sees why a factory change is idle, not just that it
  is.

## Affected

- **Area:** the factory's machine budget (`machine_slots()`, the gate queue's tickets), its run
  records, the board, close's measuring, the retrospective.
- **Files & components:** `plugins/factory/scripts/factory.py` (`machine_slots()`, the ticket's
  content, where each heavy step records its wait), `scripts/factory_records.py` (the new record's
  reader, pinned to the factory's), `scripts/sdlc.py` (`gate_queue()`, `status`),
  `scripts/board.py` and `scripts/board.html` (the card, the band), `scripts/closing.py`
  (`_ready_split()`, `_idle_split()`), `scripts/metrics.py` (the split's causes), `scripts/retro.py`,
  `tests/fixtures/board/`, their tests, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- **Downstream:** anyone watching the board while the factory runs; every close of a factory change
  and every retrospective after it.
- **Contracts:** the board writes nothing and takes no lock; `factory.py` never imports `sdlc.py`,
  and core reads the factory's records only through `factory_records.py`'s pinned copies;
  `metrics.py` stays pure, and its trailer and event list are extended, never redefined.

## Constraints

- The board and `status` read the queue's tickets and the slot locks read-only, never creating,
  taking or removing one.
- A ticket or record written by an older factory (no cause, no kind) still reads, as an unknown
  cause, never an error.
- Recording a wait never changes when a step starts or how the slots are handed out.

## Open questions

- ~~Does the band's memory reading come from the last wait's record, or does the board read the
  machine's memory itself on each poll?~~ Resolved: from the last wait's reading, kept in
  `MACHINE_READING` (spec R5, R7).
- ~~Is the per-change wait a new record file in `runs/`, or a line in each step's existing record?~~
  Resolved: a new file, `runs/machine-waits.jsonl` (spec R10).
