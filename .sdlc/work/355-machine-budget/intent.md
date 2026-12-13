---
id: 355
slug: machine-budget
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T01:45Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-7
depends_on: [354]
serves: [O5]
origin: self
---

# 355 — One machine budget for the factory instead of separate contention knobs

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Building changes in parallel on one machine fights for CPU and memory at every stage, not only in
gates. On 2026-12-13 three builders and one round gate on a 10-core laptop pushed the load average
to 92, and every gate ran several times slower than it does alone (the full suite takes about
8.5 minutes on an idle machine).

Today's controls are separate, and they cover only gates: `gate_jobs` slots (locks in the git
common dir, handed out in `queue_order()`), the `SDLC_CPUS` share each check is given (cores
divided by `gate_jobs`, which agent sessions also inherit, so with `gate_jobs = 1` every agent is
told it may use all 10 cores), and the memory-pressure wait before a gate. Agent sessions, the
commands they run themselves (a builder's or behaviour reviewer's own pytest), prechecks and
accepts, the train's tip gate and the UI reviewers' screenshot runs start whenever the supervisor
or the loop reaches them, whatever else holds the machine. So the person has to judge by hand how
many builds the machine can take, and a bad guess costs every change in flight. A host that wants
to tune this has one knob that means "gates" and nothing for the rest.

## Outcome

- One budget for the machine, set by one key in the base branch's `.sdlc/factory.toml` (proposed:
  `[machine] slots`). Unset, it is a safe default worked out from the machine's cores, so a host
  sets nothing. `gate_jobs` still works, read as a deprecated alias with an entry in
  `.sdlc/deprecations.toml`, so no host's config breaks.
- Every heavy step the factory starts takes a fixed, plugin-defined weight from that one pool
  before it starts, through the gate queue that already exists: a gate (round, landing and train
  tip), a build (`[commands] build`), a precheck or accept, a screenshot run, and each agent
  session. A step waits its turn in `queue_order()` (landings first, then urgent, then the longest
  wait) and never fails or is refused because the pool is full; the wait is not counted in its own
  time.
- Memory pressure is one more reason to wait under the same rule, for every kind of step, not only
  gates.
- Each step, agent sessions included, is told its share of the machine in `SDLC_CPUS` (the contract
  hosts already read), sized to the step's weight, not to the whole machine. The builder and the
  reviewers that run commands are asked, in plain words in their agent prompts, to keep what they
  run within that share, never as a pytest flag, so it holds for any host's tooling.
- The host's own busy resources stay `[park]`, unchanged: two concepts in all, the local machine
  budget (the plugin's) and outside resources (the host's).
- `status` and the gate queue's readers (`gate_queue()`, the board's strip) still read the queue,
  now showing every kind of step waiting, not only gates.
- Documented in `plugins/factory/README.md` (*Configuration* and the gate section) and
  `docs/REFERENCE.md` where it lists the factory's keys.
- Tests cover: the default from the core count; `gate_jobs` read as the alias; each kind of step
  taking its weight and waiting when the pool is full; the share each is told; memory pressure
  holding every kind; a full pool never failing a step.

## Affected

- **Area:** the factory's scheduling of the machine.
- **Files & components:** `plugins/factory/scripts/factory.py` (`gate_slot()`, `_gate_jobs()`,
  `cpu_share()`, `child_env()`, `queue_order()`, `gate_queue_at()`, `agent`, `gate`, `precheck`,
  `accept`, `shots()`), `plugins/factory/scripts/landing.py` (the train's gates and builds),
  `scripts/sdlc.py` (its copies: `_gate_jobs_at()`, `cpu_share()`, `gate_queue()`, the hand
  gate's slot), `plugins/factory/agents/*.md`, `plugins/factory/README.md`, `docs/REFERENCE.md`,
  `.sdlc/deprecations.toml`, `.sdlc/factory.toml`, and the tests that pin the copies.
- **Downstream:** every factory run, the hand gate (`sdlc.py gate`), the board and `status`, and
  autopilot, which starts the same steps.
- **Contracts:** `gate_jobs` (a key hosts already set, its meaning widened: hence Tier 2), the
  `SDLC_CPUS` value a host's check and an agent are told, the gate queue's ticket format that core
  and the factory both read (pinned copies).

## Constraints

- Never a step refused or failed for want of slots: it waits, bounded as the gate's slot wait is
  today, and a wait past that bound is reported the way a busy gate is now.
- The lock stays in the git common dir and works across every worktree, as `gate_jobs` slots do.
- No OS-level limits (no cgroups, `nice` or process killing): an agent's own commands are asked to
  keep within their share, not forced.
- Runs on Windows as today (no `fcntl` at top level).
- `factory.py` never imports `sdlc.py`; the copies stay pinned by tests.

## Open questions

- The default pool size from the core count, and each kind of step's weight: is a gate "most of the
  pool" (so it runs beside one or two agents) or all of it?
- Should an agent session hold its slot for its whole run (most of which waits on the model), or
  only while it runs commands? Holding it for the whole run is simpler; it may leave the pool idle.
- Does the hand gate (`sdlc.py gate`), a person's own command, take from the same pool?
