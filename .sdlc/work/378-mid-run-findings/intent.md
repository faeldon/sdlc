---
id: 378
slug: mid-run-findings
tier: 2
impact: minor
stage: shipped
created: 2026-12-14
opened: 2026-12-14T12:41Z
updated: 2026-12-15
shipped: 2026-12-15
idea: 2026-12-14-25
depends_on:
serves: [O6]
origin: self
---

# 378 — Mid-run findings and directions as a native part of the factory

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A person can already steer a running build: a `(person, direction)` line in the change's ledger
(`DIRECTION_RE`, `read_directions()`, `plugins/factory/scripts/factory.py` ~7058), which `verdicts`
sends to the builder as its own `direct` step. Only that last step is formal (2026-12-14-25):

- **Nothing surfaces a builder's finding mid-run.** A builder that finds the work's scope is wrong
  files it as a default, which the person sees only in the approver's decision after every round,
  unless the supervisor happens to read the build report.
- **A direction that adds scope has no requirement to land in.** Reviewers check the spec's
  numbered requirements, so they can't check it, and the spec stops describing what was built.
- **Writing a direction can stop the run.** The build skill says to write the person's words into
  `decisions.md` at once, but `session_edits()` (~4389) compares the ledger before and after every
  agent session and stops the change when it changed, blaming the agent running. A direction
  written while a builder or reviewer session is in flight stops the change as if that agent had
  edited the ledger, and the person has to remove the ledger by hand and rerun the build to go on
  (it happened to 376-bash-rules-keep-holds).
- **The mechanism is documented only in the build skill**, not in the factory README or
  `docs/REFERENCE.md`.
- **Under autopilot no person is there**, and a scope finding goes through on its default.

## Outcome

- A direction the person gives while an agent session is running reaches the builder at its next
  step, and never stops the change or is blamed on that agent.
- A builder or reviewer can raise a **finding**, a kind beside default and blocking, that reaches
  the person at once (the supervisor reports it, the board and `/sdlc:status` show it) without
  stopping the run.
- An accepted direction that adds scope becomes a numbered requirement by one fixed edit of
  `spec.md`, the counterpart of `move`, recorded in the ledger and made only on the person's word,
  so reviewers check it and the spec describes what was built.
- Autopilot holds a change that carries a finding no person has seen.
- The factory README and `docs/REFERENCE.md` describe directions, findings and the spec amendment.
- **Moves O6:** a factory-built change stops its person for what needs them as soon as it's found,
  not at the end of the run, and a person's steer never costs a stop of its own.

## Affected

- **Area:** the factory's supervisor loop, its decision ledger and autopilot.
- **Files & components:** `plugins/factory/scripts/factory.py` (`read_directions()`,
  `session_edits()` and `WATCHED`, `decisions`, `verdicts`, `move_spec()` beside the new
  amendment), `plugins/factory/scripts/autopilot.py` (`hold_causes()`),
  `plugins/factory/skills/build/SKILL.md`, the agent prompts that raise decisions
  (`plugins/factory/agents/builder.md`, the reviewers), `scripts/factory_records.py` and
  `scripts/board.py` if the board shows findings, the factory README, `docs/REFERENCE.md`, `tests/`.
- **Downstream:** every factory run, the board, `/sdlc:status`'s *Needs you*, autopilot.
- **Contracts:** "no agent edits an approved spec" (`move` is the one fixed edit today); the
  ledger's line shapes, which `factory_records.py` copies and tests pin; `session_edits()`'s guard
  that no agent changes `decisions.md`, `spec.md` or `runs/unrecorded`; autopilot's holds.

## Constraints

- The guard stays: no agent may edit the ledger or the spec. Only where the person's own write
  comes from changes, never what an agent may do.
- The spec changes only by a fixed edit on the person's word, recorded, as `move` does: never by
  an agent and never by the supervisor's own reading.
- A finding never stops a run by itself; only blocking decisions stop.

## Open questions

- ~~How does a direction written mid-session avoid the guard: an inbox file the script moves into the
  ledger between sessions, a ledger diff the guard reads as the person's when it only adds a
  person's line, or something else? Which one can't be used by an agent to slip its own edit in?~~
  Resolved: `factory.py tell` writes it and records a person's-write row in the records ledger;
  `session_edits()` accepts a change that chains through those rows, and an agent's edit before
  or after breaks the chain (spec R1–R5).
- ~~What shape is a finding (`- FINDING:` beside `- DECISION:`?), who may raise one, and what does the
  supervisor do with it beyond reporting it?~~ Resolved: its own `- FINDING:` line from any reply
  `raised_decisions()` reads, a fourth ledger kind shown under Needs you, cleared only by the
  person (R6–R10).
- ~~Does the spec amendment add a requirement only, or also edit one, and what does the reviewers'
  next round read?~~ Resolved: it adds one requirement only; reviewers read `spec.md` as it stands
  (R11–R13).
