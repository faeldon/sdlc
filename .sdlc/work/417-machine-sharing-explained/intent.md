---
id: 417
slug: machine-sharing-explained
tier: 1
impact: none
stage: shipped
created: 2026-12-17
opened: 2026-12-16T23:07Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-17-4
depends_on:
serves: [O3]
origin: self
---

# 417 — How the factory shares the machine, explained

## Problem

The rules for how parallel changes share one machine are all written down, but only as contract
prose. `plugins/factory/README.md` (about lines 315–465, the *One machine budget*, *Per-command
slots* and *The gate queue* bullets) and `docs/REFERENCE.md`'s *The machine's share: `SDLC_CPUS`*
state every rule exactly: slots and the plugin's weights per kind of step, per-command holds for
agents, `gate_jobs` turns, the memory veto, admission by measured fit against the load average,
owed cores, the queue's order, `SLOT_WAIT` and parking. They are written for someone checking a
rule, one dense paragraph per mechanism, and nowhere is there the model a newcomer needs first.

So the board's machine strip is hard to read without reading the code. On 2026-12-17 it showed
`1 of 10 slots in use` while six agent commands waited with `cores busy`. That was correct: the
1-minute load average was 12–15 against 10 cores, still decaying from a burst of builds, with
Docker's VM, `fseventsd` and XProtect using about three cores the factory never booked. But
working that out took reading `_cpu_busy()` and the admission loop in `factory.py`.

## Outcome

- A new `plugins/factory/MACHINE.md` explains, for someone new to the plugin:
  - **the model**: slots are a booking ledger, not a CPU fence; each kind of step has a weight;
    a hold lasts while the step (or, for an agent, each Bash command) runs;
  - **the admission path** a step passes in order: its slots free, then no memory pressure, then
    (admitted by measured fit) its cores fitting under the usable cores beside the load average or
    the other holds' declared cores, whichever is larger, with the fixed weight as the fallback;
  - **the queue**: its order (landings, urgent, dependents and the longest wait), and why cores
    owed to a step ahead count as in use, so a light step never overtakes a heavy one;
  - **reading what you see**: the board's strip, `sdlc.py status`'s `Machine` line, each
    `waiting for …` message and each ticket cause (`slots full`, `memory pressure`, `cores busy`);
  - **worked cases**: free slots with nothing starting (a lagging load average, work outside the
    factory), a gate admitted by fit beside agents, a memory veto, a wait past `SLOT_WAIT`;
  - **tuning**: `[machine] slots`, `commands.round_check`, how many changes to run at once, and
    where the evidence is (`runs/machine-use.jsonl`, the `Sdlc-Use` trailers, the retrospective's
    cores-used figures).
- It explains and points back: each rule it describes links to the README bullet or REFERENCE
  section that states it, and it restates no rule's exact numbers where the contract already does,
  so the contract stays in one place.
- The factory README's machine bullets and REFERENCE.md's *The machine's share* section each link
  to it, and any doc list or test that enumerates the factory's docs names it.
- Every name it uses (a function, a file, a key, a message) exists in the code as written.
- `./check.sh` passes.
- **Moves O3:** a person can tell a stuck run from a busy machine without asking, so fewer stops.

## Affected

- **Area:** the factory's docs.
- **Files & components:** a new `plugins/factory/MACHINE.md`; `plugins/factory/README.md` and
  `docs/REFERENCE.md` (one link each); possibly `docs/FEATURES.md` or a doc list a test reads.
- **Downstream:** readers only; no code reads it.
- **Contracts:** the contract stays in the README and REFERENCE.md; nothing names a host or the
  author's machine.

## Constraints

- No code changes.
- Describe the wording the code prints today; change 411 (machine words say what they count) is
  rewording the strip, so a phrase it changes is quoted as the code holds it when this lands.

## Open questions

- None.

## Approach

Read the machine bullets in `plugins/factory/README.md`, REFERENCE.md's *The machine's share*, and
the code they describe (`step_weight()`, `machine_slots()`, the admission loop around
`_cpu_busy()` and `_waiting_cores()`, `queue_order()`, `machine_use()`, `CAUSE_WORDS`), then write
`MACHINE.md` in the order the Outcome gives, plain words first and a pointer to the rule after each
part. Add one link from each contract doc. Check every name it uses against the code.
