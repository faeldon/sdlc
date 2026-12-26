---
id: 592
slug: offer-hold-and-build
tier: 1
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T03:44Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-18
depends_on:
serves: [O3]
origin: self
---

# 592 — Offer both the hold and an immediate build when a change overlaps open ones

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a change or seed only overlaps open changes, with no `depends_on:` wait, the build question
asks with `yes` first and leaves the hold, `yes, build once <numbers> land`, as a typed answer on
its `Also, typed:` line (`held_question()` in `plugins/factory/scripts/holding.py`, `first` false:
`shown = plain`, the hold only on `typed`). At 591's question (seed 2026-12-26-15), whose overlaps
reached the same code as four open changes, the supervisor recommended the hold in prose and the
person had to type it. In the person's words: "the option where you build it before the other
changes land is not in the options. It should be there … I don't really care whether it's first or
second entry as long as both options are available. The first option would be your recommendations
on how to land, and the second option could be just yes and start building it immediately."

- **Moves O3:** the question the person answers offers both real choices, so neither costs a typed
  answer they have to know about.

## Outcome

- Whenever a change or seed overlaps an open change, its build question's dialog offers both the
  hold (`hold.answer`) and `yes`.
- The script says which comes first and is recommended: the hold, when any overlap is in the same
  code (`same_code()`); `yes`, when they only share files. `start`'s `hold` gives it as
  `recommended`, and the skill marks that option `(Recommended)`.
- The answer pushed out of the four goes to `hold.typed`, still taken when typed; `hold.plain`
  stays typed. A `depends_on:` wait is as it is today.

## Adds or removes

Changes the order and membership of the dialog's answers for an overlap, and adds one field,
`hold.recommended`. It adds no answer and no approval: the hold's answer and its run are the same
as when typed today. Nothing underneath would do it: the answers are built in `held_question()`
alone.

## Affected

- **Area:** the factory's build question.
- **Files & components:** `plugins/factory/scripts/holding.py` (`held_question()`),
  `plugins/factory/skills/build/SKILL.md` (Step 2's paragraph on a hold), the factory README where
  it words the overlap's answers, and the tests of the hold's question.
- **Downstream:** every `/sdlc-factory:build` on a change or seed with an overlap; autopilot, which
  never asks, is unaffected.
- **Contracts:** a skill's WAIT step: the question still asks literally what `start` prints and
  approves what it approved; only which answers are one click changes. 302 R9 and 460's rule that
  an overlap holds nothing stay true: the hold is offered, never applied.

## Constraints

- An overlap still holds nothing unless the person picks the hold.
- The recommendation is the script's, never the supervisor's.
- `show the details` stays in the dialog.
- A seed's `hold_only` question and a `depends_on:` wait (`first` true) are unchanged.

## Open questions

- Which answer drops to typed to fit four? Recommended: `revise a requirement` for a Tier 2 seed
  (`change the tier` already typed), `change the tier` for a Tier 1 seed, and `change the reviewers
  or rounds` for a change.

## Approach

In `held_question()`, when no wait holds (`first` false) but there is an overlap, build the answers
as `[answer, "yes", …rest]` when any overlap is in the same code, and `["yes", answer, …rest]`
otherwise; keep the first four in the dialog and put the rest, then `plain_hold`, on `typed`.
Return `recommended` (`"hold"` or `"yes"`) in `hold`. The question's clause keeps naming each
overlap and whether it is in the same code, and words the recommendation's reason in one line
(`Recommended: hold, since it reaches the same code as <change>'s <symbols>`). In the build skill's
Step 2, replace the sentence saying `hold.answer` is no option with overlaps alone: both are
offered, in the order printed, the `recommended` one marked `(Recommended)`. Update the README's
wording of the overlap question and the tests that pin `shown` and `typed` for an overlap.
