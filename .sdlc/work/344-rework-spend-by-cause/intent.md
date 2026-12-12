---
id: 344
slug: rework-spend-by-cause
tier: 2
impact: minor
stage: shipped
created: 2026-12-12
opened: 2026-12-12T00:49Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-11
depends_on:
serves: [O4]
origin: self
---

# 344 — A factory change's rework spend is split by what sent the build back

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The 2026-12-11 retrospective's Cost insight found that waste is 0.24 of spend ($102.21 of $432.78).
Most of that is rework: $80.32 over 213 runs. Few builds pass the first time: 0.29 at Tier 1
(n 21) and 0.09 at Tier 2 (n 23). But `retro`'s `_cost()` only sums the runs whose purpose is
`rework` (`factory_records.PURPOSES`/`WASTE`), so the figures show the total and not the cause.
The retrospective couldn't say which reviewer's kept findings, which kind of finding, or a
decision's answer sent the builder back most often, so it couldn't name the round worth cutting
(seed 2026-12-11-11).

Each rework round already has a record of why it ran: `reviews/round-<N>/verified.md` holds the
arbiter's KEPT lines, each traceable to the reviewer that raised it. A `decided` or `direct`
builder step has its ledger line. Nothing joins those records to the run's cost row.

## Outcome

- Every rework run's spend can be attributed to its causes from the change's own records: each
  reviewer role whose KEPT findings it addressed (code, security, test, behaviour, docs, ui, ux),
  and, separately, a person's answer or direction. A run with several causes is shared out by a
  stated rule, so the parts sum to the run's dollars and minutes exactly.
- `retro`'s Cost band shows rework spend by cause, beside the waste parts it shows today, with
  `n` and coverage. A change whose records can't say is counted as unattributed, never 0.
- The next retrospective can name the cause that sends the most builds back, in dollars and
  in rounds.

## Affected

- **Area:** the factory's run records, and the retrospective's Cost band
- **Files & components:** `scripts/factory_records.py` (`spend_rows()`, reading `verified.md`),
  `scripts/retro.py` (`_cost()` and the report's Cost section), possibly
  `plugins/factory/scripts/factory.py` if a rework run's cost row has to name its round or
  trigger, `docs/REFERENCE.md` (*Metrics* or *Retrospectives*), tests
- **Downstream:** every retrospective's Cost band, the `sdlc:insight` agent's Cost question, and
  the host repos' figures
- **Contracts:** `factory_records.py` is pure (no subprocess, no import of `sdlc.py`) and its
  copies of `factory.py`'s parsing stay pinned by tests; `runs/costs.jsonl`'s rows are read by
  older retrospectives, so any new field is additive; `retro` stays read-only but for its report

## Constraints

- The waste total and every part `retro` shows today keep their values.
- An older change's records, with no attribution, read as unattributed, not as an error.
- Attribution comes from records alone (`verified.md`, the ledger), never from an agent's
  judgement after the fact.

## Open questions

- ~~When a rework round addresses KEPT lines from several reviewers, is its cost shared by line
  count, by reviewer, or shown as a multi-cause row?~~ Resolved: by KEPT line count, exact to the
  unit (spec R1, R5).
- ~~Do gate-fix and mend runs need the same split, or only rework?~~ Resolved: only rework; gate-fix
  and mend already name their causes (spec R6).
- ~~Does `costs.jsonl` need a `round`/`trigger` field to join a run to its `verified.md`, or can the
  join be made from what it holds already?~~ Resolved: no new field; every row carries `task` and
  `round` already.
