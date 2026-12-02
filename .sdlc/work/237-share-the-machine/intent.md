---
id: 237
slug: share-the-machine
tier: 2
impact: minor
stage: shipped
created: 2026-12-02
opened: 2026-12-02T08:21Z
updated: 2026-12-02
shipped: 2026-12-02
idea: 2026-11-22-38
depends_on:
serves: [O6]
origin: self
---

# 237 — Host commands share the machine's cores, and gates wait out memory pressure

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Nothing the plugin starts knows how many other processes share the machine with it. `gate_slot()`
in `plugins/factory/scripts/factory.py` limits how many gates run at once to `gate_jobs`, but each
gate runs the base branch's `[commands] check` as if the machine were its own, and this repo's
`check.sh` runs `pytest -q -n auto`. On 2026-11-22 two gates ran at once on an 18-core machine:
36 pytest workers, swap exhausted, and the whole machine slowed, sessions and the board included.
Raising `gate_jobs` makes it worse, not better. Builders are no different: each factory agent
session that runs `./check.sh` while it builds starts one worker per core too, beside the gates and
the other builders. And nothing looks at memory: a gate takes a free slot and starts even when the
machine is already short of it, then fails or times out for reasons that have nothing to do with
the change.

## Outcome

- **Moves O6:** a factory-built change stops for a gate that fails or times out on its own
  merits, never for one that starved beside another; two gates at once no longer exhaust swap.
- One helper computes the share and the environment for every host command the script runs:
  `SDLC_CPUS` = cores ÷ `gate_jobs` (at least 1), given to `_run_check()`'s check and build, to
  the agent sessions `factory.py agent` starts (`agent_env()`), and to the hand gate's command
  (`sdlc.py gate`), through its pinned copy. With `gate_jobs = 2` on 18 cores, it's 9.
- This repo's `check.sh` runs `pytest -n "${SDLC_CPUS:-auto}"`; `./check.sh` run by hand behaves
  as today.
- A gate, the factory's or the hand one, waits while the machine reports memory pressure before
  taking a free slot, says why once on stderr, and is bounded as the slot wait is. A platform with
  no reading never waits.
- `docs/REFERENCE.md` and the factory README say the variable exists, what it holds, and how a
  host's check might use it (`-n`, `-j`, `--jobs`).
- Tests pin the variable in each place it's given, the share's arithmetic, and the memory wait
  against a stand-in reading; the hand gate's copies stay pinned to the factory's.

## Affected

- **Area:** how the scripts run a host's commands and agent sessions: the factory's gate and
  agents, `sdlc.py`'s hand gate, this repo's `check.sh`.
- **Files & components:** `plugins/factory/scripts/factory.py` (`gate_slot()`, `_run_check()`,
  `agent_env()`), `scripts/sdlc.py` (`_hand_slot()`, `cmd_gate()`), `check.sh`,
  `tests/test_hand_gate.py`, the factory's gate and agent tests, `plugins/factory/README.md`,
  `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (*The gate*).
- **Downstream:** every host whose check the factory or the hand gate runs: a new variable it can
  read or ignore, and a wait before its gate. Every builder session gets the variable too.
  Autopilot's and the train's gate steps already handle a wait past `SLOT_WAIT` as a park.
- **Contracts:** `_run_check()` and `factory.py agent` stay the only places the factory runs a
  host's command or `claude`; the hand gate's copies pinned by `tests/test_hand_gate.py`; the
  scripts run on Windows; `gate_jobs` read from the base branch.

## Constraints

- Additive: a host whose check ignores `SDLC_CPUS` behaves exactly as today, and `gate_jobs = 1`
  gives every command the whole machine.
- A memory reading that's missing or fails never blocks or fails a gate: it counts as no
  pressure.
- The wait is bounded and says why, so a park or a stop names memory, not a full slot.
- Out of scope: memory waits outside the gate, slots for agents, config for the share, and ship's
  and retro's commands. Each waits for a retro's evidence.
- Nothing here names a machine or a host repo.

## Open questions

- ~~How is memory pressure read on each platform (macOS `vm.memory_pressure`, Linux PSI or
  `MemAvailable`, Windows `GlobalMemoryStatusEx`), and what counts as pressure?~~ Resolved: spec
  R6 — macOS `kern.memorystatus_vm_pressure_level` ≥ 2, Linux PSI `some avg10` ≥ 10 else
  `MemAvailable` < 10%, Windows load ≥ 90; any failure is no reading.
- ~~Does a memory wait share `SLOT_WAIT`'s bound and its park (`RESOURCE: gate`), or have a
  resource name of its own?~~ Resolved: spec R8–R9 — one clock with the slot wait, bounded by
  `SLOT_WAIT`, but its park and refusal name `memory`.
- ~~Are cores counted with `os.cpu_count()` or `os.process_cpu_count()` (affinity and cgroups,
  Python 3.13+)?~~ Resolved: spec R1 — `process_cpu_count()` where present, else
  `sched_getaffinity`, else `cpu_count()`.
- ~~Should agents get the same share as gates, given builders and gates both count against
  `gate_jobs` but only gates hold a slot?~~ Resolved: spec R3 — yes, the same share.
