---
id: 720
slug: hand-gate-says-it-waits-before-giving-up
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:35Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-43
depends_on:
serves: [O3]  # inferred: O3 (Few stops), a gate red with no fault stops a change
origin: self  # proposed from 2026-12-30-43
fixes: [2026-12-30-43]
---

# 720 — The hand gate says what it waits for before it gives up

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` failed once on the remote gate of
2026-12-30, on a change that touched only prose, and passed when run by name. It gives the hand gate
0.5 seconds to find a slot, then looks for the line saying it waits.

`_hand_slot()` in `scripts/sdlc.py` stays quiet for `SLOT_GRACE` (0.25 seconds), then checks whether
its time is up before it prints that line. On a slow machine the time is already up, so it gives up
having said nothing. The factory's copy of the same loop, `machine_slots()` in
`plugins/factory/scripts/machine_pool.py`, prints first and checks after, in each of its waits, so
its tests can't fail this way.

Two more tests of the hand gate lean on the same order: `test_the_hand_gate_takes_a_gates_weight`,
whose limit of 0.3 seconds leaves less room still, and
`test_a_hand_gate_behind_the_head_waits_on_memory`, for its slot line and its memory line.

A person's gate waits up to 30 minutes, so none has met this. The cost is a gate gone red with no
fault in the change, which takes a rerun, or puts a change back from a landing.

- **Moves O3:** no gate goes red because the hand gate's tests ran on a slow machine.

## Outcome

- A hand gate that gives up on a slot or on memory has always said first what it waited for, however
  slow the machine: the same order as the factory's.
- A test shows it with a limit already past at the first look, for the slot wait and the memory
  wait, and fails on the code before this change every time, not only on a slow machine.
- The three tests above pass as they are, with no limit raised.
- Nothing else about the wait changes: the same limits, refusals and lines, and a gate that finds its
  slot within the grace still says nothing.

## Adds or removes

It adds nothing: two checks move below the lines they came before. Raising the tests' limits would
only make the failure rarer, in three places, and slow each one.

## Affected

- **Area:** the hand gate's wait for a slot (`sdlc.py gate`).
- **Files & components:** `scripts/sdlc.py` (`_hand_slot()`), `tests/test_hand_gate.py`.
- **Downstream:** none a host would notice.
- **Contracts:** none.

## Constraints

- `_hand_slot()` keeps matching `machine_slots()` where the two are meant to: the grace, the poll and
  the order in the queue.

## Open questions

## Approach

In `_hand_slot()`, move each `if time.monotonic() - start >= wait: raise …` below what its branch
prints: `MemoryTimeout` after the memory line, `SlotTimeout` after the waiting line and the place in
line, each still before its sleep and still after its ticket's cause is noted. That is
`machine_slots()`'s order.

The new test, in `tests/test_hand_gate.py`, takes `_hand_slot()` with a limit of 0 seconds, once with
the slot held and once with the slot free under memory pressure, and asserts the waiting line was
printed before the timeout was raised, and no ticket left. A limit of 0 is past at the first look on
any machine, so it needs no short sleep and no guess at speed.
