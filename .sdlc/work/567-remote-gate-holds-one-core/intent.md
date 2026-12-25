---
id: 567
slug: remote-gate-holds-one-core
tier: 2
impact: minor
stage: shipped
created: 2026-12-25
opened: 2026-12-25T07:27Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-15
depends_on:
serves: [O5]
origin: self
fixes: [2026-12-25-15]
---

# 567 — A round gate that runs on GitHub holds one core, not a gate's share

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-25-15. Since 565, this repo's `[commands] round_check` is `./check.sh --round
--remote`: `tests/remote_gate.py run` pushes the tree to the gate mirror, waits on its GitHub
Actions run, and exits 0 (green), 1 (red) or 75, on which `check.sh` runs the local `--round`
gate instead. But `factory.py gate` takes its slots before it runs the command, and sizes them as
for any gate: `run_records.step_weight("gate", slots)`, `GATE_SHARE` (three quarters) of
`[machine] slots`, or `fit_weight()` from measured history (`machine_pool.machine_slots()`).
Nothing in `factory.py` or `machine_pool.py` reads whether the command runs on this machine.

So a remote round gate holds 10.5 of 18 cores for the minutes it only pushes and polls. Seen on
2026-12-25: while 561's round 2 gate waited on mirror run 51744604147, 559's patch gate printed
`waiting for cores (10.5 of 18 reserved, load 5.8; this step needs 10.5)`. And because the queue
lets no step overtake one waiting ahead of it for cores (`_waiting_cores()`), 558's builder, whose
`factory.py` commands each need 1, waited behind 559 too: one waited the full five minutes and gave
up. The person asked: "if it's running on github why is it using 11 machine slots and blocking?"

The measured history is skewed the same way: a remote run's long wall time and near-zero CPU,
recorded in `machine-use.jsonl` as a gate's, feed `fit_weight()` for later gates that run locally.

## Outcome

- A build round's or patch round's gate whose command runs on GitHub holds about one core while it
  pushes and waits, so other changes' gates and agents start beside it.
- When the remote can't run (exit 75) and the local round gate runs instead, that local run holds a
  gate's full share, waiting its turn in the queue like any gate, never running the suite on one
  core.
- A remote run's figures never size a local gate: `fit_weight()` reads only gates that ran here.
- With no remote round check (a host without `--remote`, or `gate.mirror` unset), every gate is
  sized as today.
- **Moves O5:** fewer agent minutes spent waiting for cores no step is using.

## Adds or removes

It adds a way for the factory to know a gate's command runs elsewhere, and a smaller reservation
for one that does. Removing something would not do it: the reservation has to be taken before the
command runs, and only the command finds out whether the remote answered. The likely shape moves
the fallback's local run out of `check.sh` and into the factory (the command exits 75, and the
factory reruns the local round gate holding a full share), or has the command ask the pool for the
rest of its share before it falls back; the spec weighs them.

## Affected

- **Area:** the factory's machine pool and its gate step; this repo's remote gate helper.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_gate`, `_round_command()`),
  `plugins/factory/scripts/machine_pool.py` (`machine_slots()`, the queue), `scripts/run_records.py`
  (`step_weight()`, the machine-use rows), `tests/remote_gate.py` and `check.sh` (sensitive), and
  their tests.
- **Downstream:** every factory change gating on this machine; the board and `status`, which show
  the pool and its waits; any host that sets a remote `round_check` of its own.
- **Contracts:** the machine pool's slots and queue (`[machine] slots`, `GATE_SHARE`, no step
  overtaking one waiting for cores), the gate record as the one proof of a build, `_run_check()` as
  the one place the factory runs a host's command, and `[review] sensitive` (`check.sh`,
  `tests/remote_gate.py`).

## Constraints

- A round gate's verdict, its record and how it is vouched don't change: only what it reserves.
- A fallback never runs the full suite on a one-core reservation.
- The landing gate (`check`, `land_rest`) keeps its share: it always runs here.
- A host with no remote round check sees no change at all.

## Open questions

- ~~How does the factory know a gate runs remotely: a config key saying so, the exit code (75) handed
  back for the factory to rerun locally, or the command asking the pool for its share before it
  falls back?~~ Resolved: a base-branch key, `[commands] round_remote`, read before anything runs,
  its 75 handed back for the factory to run `round_check` here (spec R1, R2, R4).
- ~~If the fallback moves into the factory, is it a second attempt in the same gate record, and what
  does `check.sh --round --remote` do when it is run by hand?~~ Resolved: one attempt, `Command:`
  naming `round_check` (R5); by hand it exits 75 and names `./check.sh --round` (R12).
- ~~What does the remote wait hold, exactly: one agent slot, or a slot that takes no turn and no
  cores?~~ Resolved: one agent slot, no new ticket kind (R2).
- ~~Should a step that holds nothing fill cores the head of the queue can't use yet, or is that a
  separate idea?~~ Resolved: a separate idea, left out of this change (spec, *Alternatives rejected*).
