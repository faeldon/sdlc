---
id: 240
slug: spec-failure-metrics
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T00:11Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
serves: [O4]
origin: host
---

# 240 — The retrospective measures requirement failures, not just spec edits in the person's session

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`Sdlc-Rework`'s `spec_edits` and `spec_lines` count `spec.md` edits after design, read from the
person's session transcript only, so every factory change reads 0: the spec is copied in by
`write-spec`, and later fixes happen in agent sessions or at landing. All of the last 20
factory-specced changes read `spec_edits=0` on their `Close` commits, while a landed `spec.md`
against its approved `runs/spec-draft.md` shows one of them drifted by 15 lines.

Most requirement failures never become spec edits at all. Seen in a host: a factory change with 19
requirements had one that only a person could check (a paid eval run). The builder marked it
`UNTESTABLE` in two runs, both ended ESCALATE (the second after a restart), and only then was the
spec rewritten by hand: two full runs that no metric shows. So a retrospective can't tell whether
specs fail because they are too big, because of the spec-writer's model, or because of its prompt.

## Outcome

- Close writes an `Sdlc-Spec` trailer on each Tier 2 change's `Close` commit: drift (lines between
  the landed `spec.md` and the approved `runs/spec-draft.md`, and the requirement ids changed),
  revisions before the yes (the `R<n> (person, revise)` lines), requirements marked `UNTESTABLE`,
  restarts and escalations whose reasons cite a requirement, the requirement count, and the
  spec-writer's model (or `hand` for a spec written with `/sdlc:spec`).
- `retro` reports drift and failure rates by tier, requirement count and spec-writer model; a change
  closed before the trailer has its figures read from history, never written as 0.
- **Moves O4:** a retrospective can say where Tier 2 specs fail (at the yes, in the build, at
  landing) and whether size, model or prompt goes with it.

## Affected

- `scripts/metrics.py` (the trailer contract and its docstring), `scripts/closing.py` (the measure
  step), `scripts/retro.py` (the report).
- `scripts/factory_records.py`: copies of the factory's `UNTESTABLE`, decision and restart parsing,
  pinned by `tests/test_modules.py`.
- `docs/REFERENCE.md` (*Metrics*, *Retrospectives*) and `docs/FEATURES.md`.
- Read by every host's retrospective, and by anything that reads `Sdlc-*` trailers.

## Constraints

- Extend the trailer format, never redefine it: `Sdlc-Rework`'s `spec_edits` keeps its meaning.
- Measuring never fails a close: a figure it can't read is `none: <reason>`.
- Numbers and names only in trailers, never the spec's text.
- Core reads factory records only through `factory_records.py`'s pinned copies, never imports
  `factory.py`.
- A host's own history stays readable as it was.

## Open questions

- ~~A Tier 2 spec written by hand has no approved draft: what counts as drift there (the spec at the
  end of design against the spec at ship, from transcripts or a hash recorded when design ends)?~~
  Resolved: none; drift is left out for `model=hand`, never written as 0 (a hash at design's end
  is a possible follow-up).
- ~~How does the script tell that an escalation's reason "cites a requirement": an `R<n>` mention in
  `decision.md`'s reasons, or `UNTESTABLE` lines alone?~~ Resolved: an `R<n>` in the spec's
  requirements, named as a whole word in an escalating decision's reasons or Reconsider section;
  `UNTESTABLE` is counted on its own (spec R4).
- ~~Backfill: does the retrospective read older changes' figures from history each time it runs, or
  leave them uncovered?~~ Resolved: from each change's own commit, each run, held equal to close's
  line by a test (spec R8).
- ~~Where does the spec-writer's model come from: `runs/costs.jsonl`, the sessions file, or `start`'s
  `models_at` as recorded?~~ Resolved: `runs/costs.jsonl` rows with role `spec-writer`.
- ~~Does `spec_edits` in `Sdlc-Rework` stay as it is beside the new trailer, or get marked as covering
  only the person's session?~~ Resolved: it stays; its docstring says it covers what transcripts
  show (spec R7, R11).
