---
id: 341
slug: retro-intent-titles
tier: 2
impact: minor
stage: shipped
created: 2026-12-12
opened: 2026-12-12T00:41Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-8
depends_on:
serves: [O4]
origin: self
---

# 341 — A retrospective's proposed intent titles are recorded and followed through

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A retrospective turns each finding into a seed, an intent title, or a drop. `retro`'s
follow-through (`_follow_through()` in `scripts/retro.py`) scores the seeds it added and the
milestones it left open, but not the intent titles. Those are only reported in the retro skill's
Step 7 ("the proposed intent titles with `run /sdlc:intent to open it`"), and nothing records
them, so `NO_INTENTS` ("the intent titles a retrospective proposes: nothing records them") is
always in `missing`. The 2026-12-11 retrospective's Value insight named this gap: its
follow-through was 9 of 9, but it couldn't say whether any intent title it proposed was ever
opened (seed 2026-12-11-8).

## Outcome

- The retrospective records each intent title it proposes in its own commit, somewhere
  `sdlc.py retro` can read back at that commit (a section of the direction doc, say).
- The next retrospective's follow-through scores each recorded title, with a verdict as the seeds
  and milestones have (done, dropped, carried or vanished, or what fits). It counts them in `n` and
  `share`, and `missing` no longer always holds `NO_INTENTS`.
- A retrospective written before this change still reads: its titles are unmeasured, said once,
  not an error.

## Affected

- **Area:** the retrospective: `scripts/retro.py`, the retro skill, the direction doc's shape
- **Files & components:** `scripts/retro.py` (`_follow_through()`, `NO_INTENTS`, the report's
  follow-through line, `cmd_retro_commit()`'s refusals if the new section needs them),
  `skills/retro/SKILL.md` (Steps 4, 5 and 7), `templates/` or `defaults/` if the direction doc's
  shape is shipped there, `docs/REFERENCE.md` (*Retrospectives*), tests
- **Downstream:** every host's direction doc and its next retrospective's Value band, and the
  `sdlc:insight` agent that reads `follow_through`
- **Contracts:** the retro skill's WAIT (what its yes writes into the direction doc); the direction
  doc's forms that `sdlc.py retro` reads; `retro-commit` holds the direction doc, the register,
  the product doc and the report, nothing else; follow-through's JSON shape (additive); `RETIRED_KEYS`
  or `TEMPLATE_READS` if a template heading becomes something the script reads

## Constraints

- `retro-commit` stays one commit holding only what it holds now: the titles go in a file it
  already commits.
- An intent title is never matched to a change by title alone if a firmer link can be made. A
  register reference is an id or a quoted title (`ref_matches()`), and a title that is only text
  is read as a question for the person, not a count.
- A host's direction doc with no such section, and every retrospective already in history, reads as
  it does today.

## Open questions

- ~~Where do the titles live: a section of the direction doc, the report, or both?~~ Resolved: the
  direction doc, as `- I<n>.` lines under `## Proposed intents` (spec R1, R10).
- ~~How is a proposed title linked to the change that opens it: by the title as written, an id the
  retrospective gives it, or an `idea:`-style line `/sdlc:intent` writes?~~ Resolved: an `I<n>` id
  and a `proposed: [I<n>]` line `/sdlc:intent I<n>` writes; a title alone is only a `same_title`
  question (spec R4, R6, R12).
- ~~Should a title the next retrospective doesn't find be `carried` (proposed again) or
  `vanished`?~~ Resolved: `carried` while open in the doc, `vanished` once gone with no change
  naming it (spec R5).
