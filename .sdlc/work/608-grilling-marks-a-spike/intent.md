---
id: 608
slug: grilling-marks-a-spike
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:44Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-11
depends_on: [581, 585, 590, 594, 599, 600, 601, 605]
serves: [O6, O3]
origin: self
---

# 608 — Grilling marks a question that needs a spike, and the build offers it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:idea`'s grilling (`skills/idea/grill.md`) is where a complex idea's unknowns come up. It
sends Explore agents for facts, records the person's decisions, and files what nobody could settle
under the notes' *Still open*, each with a recommendation that isn't a decision. A question only an
experiment can answer (whether a thing is possible at all, which of two approaches holds up, how a
Claude Code built-in behaves) lands there as a guess. The spec-writer reads those notes but can only
read code, so it guesses again, or passes the question back as an open question.

The spike (2026-12-26-10, landed as 584, `/sdlc-factory:spike`) now settles such a question by
trying, and appends `## From a spike, <day>` to the seed's notes. But nothing connects the two:
grilling has no way to say a question needs one, and `/sdlc-factory:build <seed>` drafts the spec
without noticing an unsettled one, or showing the person what a spike found before the yes.

- **Moves O6:** a factory-built change's spec rests on what was tried, not on a guess the
  person never saw flagged.
- **Moves O3:** the question is settled before the spec, not raised again by the spec-writer, the
  builder or a reviewer after it.

## Outcome

- Grilling can mark a *Still open* line as needing a spike, saying what would settle it. The mark is
  only a line in the notes, written as the rest of the notes are, behind the idea's one yes.
- `/sdlc-factory:build <seed>` on a seed whose notes hold such a line with no spike's answer after
  it says so before the spec-writer starts, naming the question and `/sdlc-factory:spike <id>` (run
  in a session of its own, never the supervisor's), and lets the person go on without it.
- When the seed's notes hold a spike's findings, the build question names them, so the yes sees
  them; `seed`'s or `start`'s JSON says both facts, so the skill reads them rather than the notes.
- A question whose answer decides whether to file the seed at all is spiked during the idea phase
  instead: grilling says so, and the seed is filed after.
- Tests cover the marked line read, the offer's fact, and the question naming the findings.
- `./check.sh` passes.

## Adds or removes

Adds one kind of *Still open* line to grilling and two facts the seed path reads. Removing something
would not do it: the spike exists and the notes are already read; what is missing is the link, and
a person running `/sdlc-factory:spike` unprompted is what happens now, which is rarely.

## Affected

- **Area:** idea grilling, the factory's seed path, the spike.
- **Files & components:** `skills/idea/grill.md`, `plugins/factory/skills/build/seed.md`,
  `plugins/factory/scripts/factory.py` (`cmd_seed()`, `cmd_seed_start()`, the spike's
  `SPIKE_HEADING`), their tests.
- **Downstream:** every seed filed through a grilling, and every factory build of one.
- **Contracts:** the build skill's WAIT (what its question shows); grilling's notes shape (*Decided*,
  *Looked up*, *Still open*); the spike's one approval and its `## From a spike` heading;
  a spike never runs in the supervisor's session.

## Constraints

- The build never starts a spike itself: the spike is its own skill, in its own session, behind its
  own yes.
- No second WAIT in the build skill: the offer is said, and the question it already asks carries
  the facts.

## Open questions

- ~~How is a line marked?~~ Resolved: a fixed tag at the start of the Still-open bullet, pinned to the idea skill's template by a test (spec R1–R3).
- ~~Does the build stop at the offer, or go on to the spec-writer unless told?~~ Resolved: `seed` writes nothing and gives `spike_offer`; the way on is `go on` or `--without-spike` (spec R5, R6, R9).
- ~~Which spike answers count?~~ Resolved: any `## From a spike` heading after the mark, within the same seed's notes (spec R3).
