---
id: 831
slug: notes-stop-holding-a-landing
tier: 2
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-01T16:33Z
updated: 2027-01-02
shipped: 2027-01-02
idea: 2027-01-01-20
depends_on:
serves: [O3, O6]
origin: self
---

# 831 — The approver's notes stop holding up a landing, unless one says something went unchecked

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A landing can go ahead without asking when nothing about the batch needs its person. In practice it
almost never does, because the approver adds a few "worth seeing" notes to nearly every change, and
any note makes the landing ask. All 164 factory landings from 2026-12-26 to 2027-01-01 carried some.

The approver's own rules call a note "information only". Whatever a person must decide already
escalates. So the notes stop people for things that need no answer. Of 145 changes whose landing
question could be read, 12 had notes as their only reason to ask.

Some notes do say more than information. In about 1 landing in 7, one says that a reviewer didn't
check something. Nobody should lose sight of those because the landing stopped asking.

The commit also lists every note under `Shown at landing:`, even when autopilot landed the change and
no person saw them.

## Outcome

- A change whose only reason to ask was plain notes lands without asking, where the repo has
  `[land] auto` on.
- A note that says something wasn't checked or reviewed still makes the landing ask, as every note
  does today. It never makes the approver escalate, so no change gets a stop it doesn't have now.
- The notes are never lost. A landing that asks shows them, as now. One that doesn't lists them in its
  report. Both keep them on the commit, in words that don't claim a person saw them.
- Every other reason to ask works as before.
- **Moves O3:** a change that needs nothing from its person no longer stops them at the landing.
- **Moves O6:** a landing asks only for what needs its person, and still asks about what no reviewer
  checked.

## Adds or removes

It removes a reason to ask, and adds one kind of line to the approver's reply, for what went
unchecked. Two smaller options were turned down. Dropping the reason for every note would let
unchecked work land unseen. Making those notes escalate would add a stop to about 14% of landings, to
save one on about 8%. Asking the approver for fewer notes would hide useful ones.

## Affected

- **Area:** the factory's landing and its approver.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_signals()`, `decision_shown()`,
  `land_message()`), `scripts/run_records.py` (the decision's reader),
  `plugins/factory/agents/approver.md`, `plugins/factory/skills/land/SKILL.md`, the train's exit
  report in `plugins/factory/scripts/train.py`, `plugins/factory/README.md`, `docs/REFERENCE.md`, and
  their tests.
- **Downstream:** every host that lands through the factory with `[land] auto` on, which is the
  default: some of its landings will stop asking. Autopilot's change risk counts the `shown` signal,
  so a change with plain notes alone will weigh less.
- **Contracts:** when `/sdlc-factory:land`'s WAIT approves itself; the approver's reply; the landing
  commit's text; `signals=` on `Sdlc-Landed`.

## Constraints

- No other signal changes, and no change is excluded or held for a new reason.
- `shown` stays a word the readers of `signals=` know, so landings already recorded read the same.
- Autopilot holds nothing it doesn't hold today.
- When the approver isn't sure whether a note is plain information, it uses the kind that asks.
- The land skill and the approver's prompt stay within their budgets, and say each rule once.

## Open questions

- ~~How does the approver mark a note about something unchecked: a line of its own, or a mark on
  `- SHOWN:`?~~ Resolved: a line of its own, `- UNCHECKED:` (spec R1, R2).
- ~~What heading does the commit use?~~ Resolved: `Approver's notes on what went unchecked:` and
  `Approver's notes:`, the same whoever landed it (spec R7).
- ~~What of a decision written before this change, whose notes don't say which kind they are?~~
  Resolved: read by the new rule, every note plain (spec R3, and its Design, *Old decisions*).
