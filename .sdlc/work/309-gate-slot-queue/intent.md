---
id: 309
slug: gate-slot-queue
tier: 2
impact: minor
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:57Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-11-22-26
depends_on:
serves: [O3]
origin: self
---

# 309 — Gate slots go to a queue: landings first, then changes others wait on, then who waited longest

## Problem

Every factory gate, from any worktree, takes one of the base branch's `gate_jobs` slots through
`gate_slot()` in `plugins/factory/scripts/factory.py`, which polls the slot locks (and memory
pressure) until one is free: a freed slot goes to whichever poller wins, with no place in line. So
a landing train's tip gate can queue behind build rounds' gates while the base branch moves under
it (on 2026-11-22 one waited 28 minutes behind five builds), and a build gate for a change that
others wait on (named on their `depends_on:`, or held on it) has no advantage over one that blocks
nothing: on 2026-12-07 seven builds queued for one slot while 303 waited on 302, and the supervisor
could only order the gates by hand by delaying when it started them.

## Outcome

- A waiting gate leaves a ticket beside the slot locks in the git common dir (its change, level,
  process and since when), and a freed slot goes to the best ticket: by level first, landing (every
  train-tip gate and its build) above urgent above normal (build rounds); within a level, a change
  more open changes wait on goes first; then whoever has waited longest.
- `urgent` is set only by the person, through a `factory.py` command writing the git common dir,
  never a file in a tree an agent could edit; a normal ticket that has waited past a set time counts
  as urgent, so landings can't starve builds for ever.
- A ticket whose process is gone is ignored and cleared; nothing pre-empts a gate already running;
  memory pressure still holds every gate as today.
- A waiting gate says its place in line and why (its level, its dependents, its wait), and `status`
  and the board show the queue.
- With one gate waiting, or with `gate_jobs` slots to spare, a gate starts as it does today.
- **Moves O3:** the gate that unblocks the most work runs first, and a landing never waits behind
  build rounds.
