---
id: 664
slug: remote-check-takes-no-slot
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T10:06Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-33
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-28-33]
---

# 664 — A remote round check takes no slot until it runs here

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O3:** builds stop waiting minutes for cores on an idle machine while their round checks
  run on the gate mirror.

## Problem

An agent's Bash call runs through `command-run`, which holds the machine's pool for it, sized by
`command_kind()`: a `factory.py check` with `round_remote` set, or a `check.sh --remote`, is a
`remote` command, booked at the 90th percentile of past `remote` rows. Those rows are split, about 0
cores when the gate ran on the mirror and about 10 when it fell back to this machine, so every such
command books about 10 of 18 cores before it starts, even when it then runs remotely and uses none.
A second check, and every lighter command behind it (no step overtakes one waiting for cores), waits
"cores reserved" on an idle machine. Seen 2026-12-28: 660's remote check held 10.2 cores at load
3.0, and 661 and 659 waited behind it.

The booking is not needed: wherever `factory.py check` ends up running the round gate here (weighed
local by `remote_pays()`, or after the remote's `REMOTE_FALLBACK_EXIT`), `cmd_check()` already takes
a gate slot of its own through `machine_slots()`, which, with no `MACHINE_HELD` in a per-command
session, books the full gate share and waits for its cores then. And `check.sh --remote` runs
nothing heavy here: on a 75 it exits, and the agent's next, local call is booked as a `suite`.

## Outcome

- An agent's command whose kind is `remote` runs without a hold, as a slot-free read does: no
  ticket, no slot, no cores booked, no wait.
- `factory.py check`'s local leg, weighed local or fallen back, still holds a gate slot and waits for
  its cores before running, as now.
- Tests prove both: a `remote`-kind command through `command-run` leaves no hold or ticket, and a
  `cmd_check()` whose remote exits 75 runs the local command inside `machine_slots()`.
- Code left with no reader by the change (the `remote` size's booking path) is removed, unless
  something else still reads it.
- `./check.sh` passes.

## Adds or removes

Removes a booking: one branch in `command-run` stops holding the pool for `remote` commands. Nothing
is added beyond the tests.

## Affected

- **Area:** the factory's machine pool.
- **Files & components:** `plugins/factory/scripts/factory.py` (`command-run`'s hold,
  `command_kind()`, `cmd_check()`), possibly `plugins/factory/scripts/machine_pool.py`
  (`measured_cores()`'s `remote` size), the factory's tests.
- **Downstream:** the board's and `status`'s gate queue and machine line, which show fewer holds.
- **Contracts:** the pool's rules in `machine_pool.py`'s docstring (566, 577); a read stays
  slot-free (560); the gate's own booking (355, 366) is unchanged.

## Constraints

- The local run of a round gate is always booked, whichever way it comes to run here.
- No change to how a gate step (`factory.py gate`) books its remote or local runs.

## Open questions

None.

## Approach

In `command-run` (factory.py, where it sizes a command with `command_kind(command,
remote=_round_remote(root))`), run a command whose kind comes out `remote` unheld, through the same
path a slot-free read takes (`_run_unheld()`), with no `MACHINE_HELD`, so a `factory.py check` it
starts books its own gate slot in `cmd_check()` when, and only when, it runs the gate here. Update
the docstrings that say a `remote` command is booked by its measured size (566, 577 in
`command_kind()`, `measured_cores()` and the module docstrings), and remove the `remote` size's
booking path where nothing else reads it. Add a test that a `remote`-kind command run through
`command-run` takes no hold and writes no ticket, and one that `cmd_check()` with a remote exiting
`REMOTE_FALLBACK_EXIT` runs its local command inside `machine_pool.machine_slots()`.
