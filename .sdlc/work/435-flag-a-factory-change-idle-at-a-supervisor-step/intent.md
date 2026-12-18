---
id: 435
slug: flag-a-factory-change-idle-at-a-supervisor-step
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T02:37Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-4
depends_on:
serves: [O6, O2]
origin: host
closes: [432]
---

# 435 — Flag a factory change left idle at a supervisor step

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory supervisor session runs every agent, gate and check in the background, and takes the
next step only when one of them exits and wakes it: it reads `factory.py verdicts` and runs what
`next` names. When a wake-up is missed, because the session's context is summarized around the
time a step exits, or because the supervisor reads a decision and forgets the follow-up command,
the change sits at a step only the supervisor takes (`gate`, `review`, `arbitrate`, `rework`,
`approve`, `precheck`, `handback`, `mend`), with nothing running and nothing on screen saying so
(issue #432, filed from a host).

Seen in one host session: two changes waited at `gate` and `mend` for several hours after their
first build, and a third change's approver said READY but `stage <NNN> test` (handback) was never
run, so it never reached `stage: test` and the next `/sdlc-factory:land` left it out of the batch.
The person noticed, not the supervisor.

Nothing in the plugin can tell them apart today. `/sdlc:status` shows such a change under Building
as "touched N ago" (`last_touched()`, `QUIET_HOURS` in `scripts/sdlc.py`), the same as one whose
builder is mid-session. The board shows `runs/step.md`, but `factory.py` writes that only when
`verdicts --record` is read (`_record_step()`), which is exactly the read a missed wake-up skips,
so the card still names the step that already finished. The slot holds in the git common dir
(`HOLD_NAME`, `machine_use()`) show what holds machine slots, but an agent session holds them per
command, so a holdless moment doesn't mean the session has ended.

## Outcome

- For each open factory change at `stage: build`, the plugin can say, read-only, what its `next`
  is as `verdicts` would read it now, whether anything the factory started is running on it (an
  agent session, a gate, a precheck), and since when it has been idle.
- `/sdlc:status` and the board show a **Stalled** section or column for each change whose `next`
  is the supervisor's to take and on which nothing has run for more than a few minutes. Each names
  the step and the command that takes it (`/sdlc-factory:build NNN`). Each also covers a READY
  decision never handed back, which today drops out of the next landing unseen.
- The build skill (and the land skill, for a train whose loop isn't running, which status already
  marks `loop_idle`) tells the supervisor to read that list after a context summary and before
  answering "what's next", and to take each stalled change's step as `verdicts` names it.
- Tests cover a change with a finished builder and no new reading listed as stalled at `gate`, a
  change with a live agent session not listed, a READY change at `stage: build` listed at
  `handback`, and that the reading writes nothing.
- `./check.sh` passes.
- **Moves O6:** a factory-built change stops for what needs its person, and never sits unseen on
  a step its supervisor owed.
- **Moves O2:** a READY change is never left out of a landing because its handback was missed.

## Adds or removes

It adds a read-only reading (the sweep or a field on an existing reading), a status and board
section fed by it, and a line in the build and land skills. It may also add a marker of a running
agent session, if no existing record can tell a live session from a finished one. Removing nothing
underneath would do instead. The stall comes from the supervisor having to remember a background
exit, and the fix is for the script to work out what the supervisor owes rather than rely on its
memory. `runs/step.md` can't simply be written more often, because no process is left to write it
once the exit is missed.

## Affected

- **Area:** the factory's readings and records, core's status and board, the build and land skills.
- **Files & components:** `plugins/factory/scripts/factory.py` (`verdicts`' reading, the step
  record, the agent and gate starts), `scripts/factory_records.py` (core's pinned copies of any
  record it reads), `scripts/sdlc.py` (`status`, `needs_of()`, `column()`), `scripts/board.py`,
  `plugins/factory/skills/build/SKILL.md`, `plugins/factory/skills/land/SKILL.md`,
  `docs/REFERENCE.md`, `plugins/factory/README.md`, `docs/FEATURES.md`, and their tests.
- **Downstream:** a person reading `/sdlc:status` or the board in any host running the factory,
  and the supervisor session's next step. `status --json` gains a field.
- **Contracts:** core never imports `factory.py` and reads a run's files only through
  `factory_records.py`'s pinned copies. `status` and the board write nothing. `column()` is the
  one rule both share.

## Constraints

- Read-only: the reading starts nothing, writes nothing (no `runs/step.md`, no `stopped.md`), and
  never takes the step itself. The supervisor or the person does.
- `status` stays cheap: no `claude` call, no host command, no network for this.
- A live session must never be called stalled. When the reading can't tell, it says it can't
  tell, rather than flag it.
- Works the same on Windows (`tests/test_windows.py`): no platform-only module at the top of a
  script.

## Open questions

- ~~How does the reading tell a running agent session from one that ended: a marker `agent` writes
  for its session's life (a lock held by its process, as the train's run lock is), the session's
  stream file's age, or something already recorded?~~ Resolved: a busy lock each `agent`, `gate`,
  `check` and `precheck` holds for its life (spec R1).
- ~~Is it a new `factory.py sweep` command, a field on `ready` or `status`, or both?~~ Resolved:
  both, `factory.py sweep` and `status --json`'s `stalled` (spec R5, R11).
- ~~How many idle minutes make a change stalled, and is that a config key with a default or a fixed
  figure?~~ Resolved: a fixed 10 minutes, `STALL_MINUTES` (spec R5).
- ~~Does core compute `next` itself from the run's files (a copy of part of `verdicts`, pinned), or
  only read a record the factory leaves?~~ Resolved: it reads `runs/owed.md`, which the factory
  leaves (spec R2, R9).
