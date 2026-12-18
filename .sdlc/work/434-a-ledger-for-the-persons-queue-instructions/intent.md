---
id: 434
slug: a-ledger-for-the-persons-queue-instructions
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T02:33Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-5
depends_on:
serves: [O2, O6]
origin: host
closes: [433]
---

# 434 — A durable home for the person's instructions about the factory's queue

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A person tells a factory supervisor session three kinds of thing, and only two of them have a home
(issue #433, filed from a host):

1. **About one change.** This goes in that change's ledger: `factory.py tell` writes a direction
   or a finding's answer to `decisions.md`, and `factory.py hold` writes `runs/held.md`. The
   change's agents read both.
2. **A standing preference.** This lives in the session's memory files, if the session saves it.
3. **About the queue, across changes or before a change exists.** This has no home: "hold B until
   we've read A's design", "land A alone first, then the rest", "don't let B auto-continue when A
   lands", "seed X should wait for Y", "file register entries straight away during a train".

The third kind lives only in the conversation. It survives a context summary only as well as the
summary keeps it, and nothing reminds the supervisor of it later. In one host session, a change
was held by word alone, meant to stop it starting when its dependency landed. The landing then
reported it `released`. Only an unrelated new wait (its spec had drifted) stopped it from
starting.

The mechanisms that do exist don't cover it. `hold` takes a change that exists, before any builder,
waiting on changes to close (`plugins/factory/scripts/holding.py`), and the yes it records is
spent once. An `After:` line ties seeds only by the register's order. A landing's batch and order
are the person's answer at that landing's question, and aren't kept for the next one.

## Outcome

- A supervisor ledger, one file in the repo or the git common dir, holds each of the person's
  instructions about the queue. Each line has the person's words as they gave them, the change
  numbers or seed ids it names, and the condition that ends it.
- A script command writes it, the way `tell` writes a change's ledger. It is never edited by
  hand, and never written by an agent. It takes the words from a file, never from the command line,
  and records the write as the person's.
- An instruction that maps onto an existing mechanism (a `hold`, a `depends_on:`, a change's
  direction, an `After:` line) is recorded there by that mechanism, and the ledger's line points
  at it rather than repeating it.
- `/sdlc:status` and the board show each open line, with what it names.
- The build and land skills read the ledger after a context summary, and before taking a step on
  a change or seed a line names. The landing's `released` names any open line on a change it
  releases.
- A line closes when its condition is met (a named change lands, the person says so) and stays in
  history as closed, the way a hold releases.
- Tests cover writing a line from a words file, a line closing on a named change's `Close` commit,
  status and the board listing open lines and leaving closed ones out, a landing's `released`
  naming a line on the change it releases, and that no agent session can write the ledger.
- `./check.sh` passes.
- **Moves O2:** no instruction the person gave about the queue is lost to a context summary.
- **Moves O6:** the supervisor acts on what the person said, read from the repo rather than
  remembered.

## Adds or removes

It adds a ledger file, one command that writes and closes its lines, a section in status and on
the board, a field on the landing's `released`, and a line in each of the build and land skills.
Widening `hold` to cover seeds, landing order and arbitrary conditions would do some of it instead,
but `hold` is a run's approval spent once by design, and an instruction like "land A alone first"
approves nothing. So the ledger keeps the person's words, and points at `hold`, `depends_on:` and
directions wherever one of them carries the effect.

## Affected

- **Area:** the factory's records and supervisor skills, core's status and board.
- **Files & components:** `plugins/factory/scripts/factory.py` (the new command, `start`'s and the
  landing's `released`), `plugins/factory/scripts/holding.py`, `plugins/factory/scripts/landing.py`,
  `scripts/factory_records.py` (core's pinned reader), `scripts/sdlc.py` (`status`),
  `scripts/board.py`, `plugins/factory/skills/build/SKILL.md`,
  `plugins/factory/skills/land/SKILL.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`,
  `docs/FEATURES.md`, `AGENTS.md`, and their tests.
- **Downstream:** the person reading `/sdlc:status` and the board, and every supervisor session in
  a host running the factory. `status --json` gains a field.
- **Contracts:** the person's words never go on a command line and are never written by an agent
  (`tell`'s rule, `AGENT_SESSION_ENV`). Core reads a factory record only through
  `factory_records.py`'s pinned copies. `status` and the board write nothing. A write before a
  WAIT is a named exception, so a ledger line written without one must be the person's own words
  and decide nothing by itself.

## Constraints

- The ledger records and reminds, and never acts by itself: it starts, holds or lands nothing.
  A line that should stop a run does so through `hold` or `depends_on:`, which already stop one.
- If it lives in the repo, it must never ride on a change's branch, where a drop or a landing
  would conflict on it or lose it, as the register's commits never do.
- Nothing in a line names a host's project or path beyond what the person typed in their own repo.
- Works the same on Windows.

## Open questions

- ~~Where does the ledger live: a committed file on the base branch (like the register, committed
  alone), or a file in the git common dir (like the train's state), which never reaches history?~~
  Resolved: the git common dir, `sdlc-factory-supervisor.jsonl`, append-only (spec R1, Design).
- ~~Which conditions does a line take: only "until NNN lands" and "until I say", or a seed being
  opened too?~~ Resolved: `lands:<NNN>` and `said` only (spec R2, R6).
- ~~Should the landing refuse to release a change an open line names, or only name the line?~~
  Resolved: it only names the line (spec R11, R12).
- ~~Does `/sdlc:status` put an open line under Needs you, or a section of its own?~~ Resolved: a
  section of its own, *Your instructions* (spec R8).
