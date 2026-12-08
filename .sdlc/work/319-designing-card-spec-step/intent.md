---
id: 319
slug: designing-card-spec-step
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T01:04Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-11-20-11
depends_on:
serves: [O3]
origin: self
---

# 319 — A card under Designing shows its spec step and how long it has run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board's step track (`_progress()` in `scripts/board.py`) shows nothing for a change whose
first spec is being drafted: a first spec draft records no `runs/step.md`, so a card under
Designing looks idle while the spec-writer runs, and the person can't tell a draft in progress
from one waiting on them (2026-11-20-11, left by 195-designing-while-specified).

## Outcome

- A card under Designing whose spec-writer has started shows a `spec` step with its elapsed time,
  read from records the run already writes (the spec-writer's session record, its draft and
  questions files), and nothing new is written for it.
- Once the draft is in and waits on the person's yes, the card says so instead of an elapsed time.
- Every other card's step track reads as today, and a test covers each state.
- **Moves O3:** a person sees at a glance whether a Designing change needs them.

## Affected

- **Area:** the board
- **Files & components:** `scripts/board.py` (`_progress()`), `scripts/board.html` if the step
  needs its own look, `tests/test_board.py`, the board's fixture
- **Downstream:** the board's readers; the UI and UX reviewers, which join on these paths
- **Contracts:** the board writes nothing and serves `127.0.0.1` alone; it reads a run's files
  through `scripts/factory_records.py`; every node is built with `textContent`

## Constraints

- The board stays read-only: the step comes from what the run already wrote.

## Open questions

- Which record marks the spec-writer as started: its `runs/spec-writer.sessions` line, or the
  draft file's absence?

## Approach

In `_progress()`, for a change at `stage: plan` or `design` with a spec-writer session recorded
and no `spec.md` written past its scaffold, add a `spec` step: running (with its elapsed time from
the session record's time) while no draft exists, waiting on the person once `runs/spec-draft.md`
is in. Add the fixture states and tests; let the UI and UX reviewers see the card. Run the gate.
