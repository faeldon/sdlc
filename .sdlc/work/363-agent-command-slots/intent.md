---
id: 363
slug: agent-command-slots
tier: 2
impact: patch
stage: shipped
created: 2026-12-13
opened: 2026-12-13T15:05Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-13-20
depends_on: [360]
serves: [O5]
origin: self
---

# 363 — Charge machine slots for an agent's commands, not its whole session

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Charge machine slots for an agent's commands, not its whole session. Since 355, every factory
agent session takes its weight of the base branch's `[machine] slots` (`step_weight()` in
`plugins/factory/scripts/factory.py`: 1 for an agent, 2 for a UI reviewer) through `agent_hold()`
in `cmd_agent()`, as soon as nothing is left to refuse it, and holds it until the session ends.
But a session spends most of its time waiting on the model, while the commands it runs (a
reviewer's `pytest`, a builder's test slice) take nothing from the pool beyond that one slot. Only
a builder's `factory.py check` inside its session takes more, less what the session already holds
(`held_weight()`).

In a run of three builds and a landing on a 10-core machine this was wrong both ways: the load
reached 82 with nothing queued for slots when seven reviewers started together and each ran tests,
while gates waited 5–8 minutes behind slots that mostly idle sessions held. The pool serializes
gates against sessions that use almost nothing, and lets the sessions' own commands pile onto the
machine unseen.

## Outcome

- A factory agent session holds no slots of its own while it waits on the model; each command it
  runs through its Bash tool takes the command's weight of `[machine] slots` for as long as the
  command runs, through the same queue and memory check as every heavy step (`machine_slots()`),
  with `SDLC_CPUS` set to its share, and lets them go when it ends.
- The weight is the plugin's, as `step_weight()`'s is: no host key sets one, and `[machine] slots`
  still bounds every step.
- A gate waits only behind commands that are running, never behind a session thinking; the board's
  strip and the gate queue show each command's hold as they show a step's today.
- Where the session can't be made to take slots per command (the harness offers no way, or a host
  runs without the factory's machine pool), the session holds its weight for its whole life as it
  does today: nothing runs unbounded that is bounded now.
- **Moves O5:** a change's build waits less on the host's machine for the same work, so a run of
  several changes costs the host fewer minutes; the wait rows 359 records (`runs/machine-waits.jsonl`)
  and the use rows 360 records (`runs/machine-use.jsonl`) show it.

## Affected

- **Area:** the factory's machine budget (`plugins/factory/scripts/factory.py`) and how it starts
  an agent session.
- **Files & components:** `cmd_agent()`, `agent_hold()`, `machine_slots()`, `step_weight()`,
  `held_weight()`, `child_env()`, the agent launch's `claude` argv; perhaps a new `factory.py`
  command the session's hook calls; `scripts/factory_records.py`'s copy of `step_weight()`,
  `scripts/sdlc.py`'s `machine_use()` (the board's strip) and the gate queue readers;
  `plugins/factory/README.md`, `docs/REFERENCE.md`; tests in `tests/test_machine.py` and
  `tests/test_gate_queue.py`.
- **Downstream:** every factory run on a host, its gates' waits and its load; the board and
  `status`, which read holds and tickets; 360's use rows, whose `agent` row today covers a whole
  session.
- **Contracts:** the one place the factory runs `claude` (`factory.py agent`); `child_env()` and
  `take_markers()`, so no loop marker reaches a host command; core's own one hook
  (`test_sdlc_loads_nothing_from_plugins`); the evidence record (`evidence_problems()`), which
  checks the commands a reply cites against the session's own stream; the scripts running on
  Windows; `[machine]` keys' meaning.

## Constraints

- No host command runs without a pool where it runs with one today; a fallback is the whole-session
  hold, never no hold.
- The evidence record still sees each command as the agent ran it: taking slots around a command
  never changes what the stream records as run, or its exit.
- An agent can't take or skip its own slots: the hold is the script's, outside the agent's tools.
- Core still loads nothing from the factory, and its one hook stays its one.

## Open questions

- ~~How a command takes its slots: a `PreToolUse`/`PostToolUse` hook given to the session only by
  `factory.py agent` (a lock can't outlive the hook's own process), the hook rewriting the command
  to run under a `factory.py` wrapper that holds the slots, or another way the harness offers?~~
  Resolved: a `PreToolUse` hook on the session's argv rewrites each Bash call to run under
  `factory.py command-run`, which holds the slots for the command's life (spec R3–R5).
- ~~What a command weighs: one slot for any Bash call, the gate's weight for the base branch's
  `[commands] check` or a test runner, or by what 360 measured per kind?~~ Resolved: one slot per
  Bash call, kind `agent`, what a session weighed before (spec R5).
- ~~Does a UI reviewer still hold its 2 slots across its screenshots, which run outside its session?~~
  Resolved: only around `shots()`, let go before `claude` starts (spec R10).
- Does 360's `agent` use row stay per session, with the commands' rows apart?
