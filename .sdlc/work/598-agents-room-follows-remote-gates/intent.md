---
id: 598
slug: agents-room-follows-remote-gates
tier: 2
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:33Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-19
depends_on: [581, 585, 590, 594]
serves: [O5]
origin: self
fixes: [2026-12-26-19]
---

# 598 — The agents' room follows how gates run, and status shows it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-26-19 (severity med): an agent step may lock only `slot_range("agent", slots)` in
`scripts/run_records.py`, the top `slots - step_weight("gate", slots) + 1` slots. A gate weighs
`GATE_SHARE`, three quarters of the pool. On an 18-slot machine, that is 18 * 3 // 4 = 13, so
agents get slots 12–17: six in all. The rule comes from 355 R6: "so a check inside one always finds
the rest", so a builder's local check never waits behind the agents' own slots.

Gates no longer run that way by default. Round and landing gates run on GitHub first (565, 571,
572), and a remote gate holds one agent slot (`_remote_check()` in
`plugins/factory/scripts/factory.py`, `step: remote-gate`, 567). Only a fallback (exit 75), a
host with no remote command, or a gate admitted by fit runs locally. So the 13 slots held back
for a local gate mostly sit idle while agents queue.

On 2026-12-26, while 581's seven reviewers started beside 590's and 592's builders and 585's mend,
the reviewers waited 4.9 s, 6.6 s, 87.5 s and 108.3 s (581's `runs/machine-waits.jsonl`). The
machine ran at 0.2× CPU and 0.6× memory.

`status`'s machine line (`scripts/sdlc.py`, `■ Machine: {used} of {slots} slots in use`) and the
board's say "6 of 18 slots in use (agent 6)". That reads as plenty free while the agents' room is
full. So a wait worded "slots full" (`CAUSE_WORDS`) looks false, and the person asked why.

- **Moves O5:** a factory run's agents stop waiting on slots kept for work that runs elsewhere, so
  agent minutes per stage fall on a busy machine. The person can read the agents' room from the
  machine line without asking.

## Outcome

- With the base branch's gates running remotely first (`[commands] round_remote`, and
  `land_remote` at landing), agents may use more of the pool than the slots a local gate leaves.
  How much more is the spec's call. On the 2026-12-26 load (eleven agent steps on 18 slots at 0.2×
  CPU), no agent step waits on slots.
- A gate that falls back to running locally (exit 75), or a host with no remote command, still
  starts without starving: the 355 R6 guarantee holds for every gate that runs here. The spec says
  how: a slot reservation kept smaller, gates preempting the agents' queue, or something else.
- `status`'s and the board's machine line shows the agents' room beside the pool, for example
  `agents 6 of 6`, so a `slots full` wait can be checked against it.
- A test pins the agents' room for a remote-first host and for a local-only host, and the machine
  line's wording.
- `./check.sh` passes.

## Adds or removes

It changes a fixed reservation, the agents' range, into one that follows how the base branch's
gates run. It adds no config key unless the spec finds one needed. Removing the reservation
outright, so agents take any slot, would be simpler, but breaks 355 R6 for a local fallback. That
is the case the reservation exists for.

## Affected

- **Area:** the factory's machine pool, and how `status` and the board report it.
- **Files & components:**
  - `scripts/run_records.py`: `slot_range()`, `slot_pick()`, `take_plan()`, `step_weight()`,
    `GATE_SHARE`;
  - `plugins/factory/scripts/machine_pool.py`: `machine_slots()`, `CAUSE_WORDS`'s callers;
  - `plugins/factory/scripts/factory.py`: `_remote_check()` and the landing gate's remote path;
  - `scripts/sdlc.py`: `machine_use()` and the `■ Machine` line;
  - `scripts/board.html` and `scripts/board.py`;
  - the factory README's slots sections, and `docs/REFERENCE.md` where it describes the pool;
  - their tests (`tests/test_machine*.py`, `tests/test_board*.py`).
- **Downstream:** every host that runs the factory, remote gates or not.
- **Contracts:**
  - `scripts/run_records.py` stays pure, with no subprocess and no import of `sdlc.py`;
  - the board builds every node with `textContent`;
  - `CAUSE_WORDS` is the same in `sdlc.py` and `board.html`;
  - Windows rules for any new subprocess.

## Constraints

- No gate that runs locally waits longer than it does today because agents took its room.
- A host with no remote gate behaves exactly as today.
- How gates run is read from the base branch's config, as `risk_paths()` reads it, so a change
  can't widen its own agents' room.
- The machine line stays one line.

## Open questions

- ~~How large is the agents' room when gates run remotely first: the whole pool, or the pool less
  one gate's measured-fit weight kept for a fallback?~~ Resolved: only an agent's `small` commands get the wide room, every slot but the gates' turn (17 of 18), on a remote-first base branch; every other hold keeps today's agents' room (spec R1, R2).
- ~~What happens to agents already holding slots when a local fallback gate needs them: does the
  gate wait for them to finish, or take the next freed ones ahead of queued agents?~~ Resolved: while a gate or accept ticket waits, `small` commands keep to the agents' room, and no running command is held back (spec R5, R6).
- ~~Does the agents' room follow `[commands] round_remote` alone, or also whether recent remote runs
  have been falling back (a billing stop, an outage)?~~ Resolved: config alone, `round_check` and `round_remote` on the base branch (spec R3, R7).
- ~~Should the `slots full` wait say which room is full, `agent slots full` or `gate turn busy`?~~ Resolved: no; the machine line's new `agents <n> of <n>` figures make the wait checkable, and `CAUSE_WORDS` stays shared and unchanged (spec R8, R9).
