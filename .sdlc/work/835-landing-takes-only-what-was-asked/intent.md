---
id: 835
slug: landing-takes-only-what-was-asked
tier: 1
impact: patch
stage: shipped
created: 2027-01-02
opened: 2027-01-01T16:13Z
updated: 2027-01-02
shipped: 2027-01-02
idea: [2027-01-01-23, 2027-01-01-24]
depends_on:
serves: [O6, O4]
origin: self
---

# 835 — A person's landing takes only what its last question covered, and records that landing's signals

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two things the landing says about a person's yes can be untrue.

- **A yes can land a change it was never asked about.** `train --begin --by person` can begin with a
  change the last landing question didn't cover. Only `--way direct` compares the changes with that
  question's batch. Any other landing lets a change in when its acceptance checks and its skills'
  cases haven't changed since it was last shown, or it has none. In a scratch repo, a train whose
  last question covered only the second of two changes began with both. The uncovered change's open
  findings are then ticked `seen at landing`, and its commit records the signals of an older question.
- **A change landed again keeps the wrong signals.** When a person's train commits a change and puts
  it back, and a later person's train lands it, the commit keeps the first train's `signals=`.
  `_relanded_by_person()` rewrites the field only when the earlier commit was `by=auto` or
  `by=autopilot`. The retrospective then counts signals the landing that counted never raised, and
  misses the ones it did.

## Outcome

- `train --begin --by person` refuses when any change named isn't in the last landing question's
  batch. It names each such change, says to ask again with `/sdlc-factory:land`, and moves nothing.
- It refuses the same way when there is no record of a question, or the record can't be read.
- A subset of the batch still begins, as `leave one out` needs. `--by auto` and `--by autopilot`
  behave as they do today.
- A change committed by one person's train and landed by a later one has the later landing's
  `signals=` on its commit. Nothing else in the message changes, and a second run changes nothing.
- **Moves O6:** a landing never takes in a change, or marks a finding as seen, that its person wasn't
  just asked about.
- **Moves O4:** the retrospective's count of what makes landings ask comes from the landing that
  counted.

## Adds or removes

It adds one refusal, and widens one rewrite that is already there. Filtering only the recorded
signals by batch would be smaller, but the uncovered change would still land and its findings would
still be ticked. With the refusal, no filter is needed.

## Affected

- **Area:** the factory's landing.
- **Files & components:** `plugins/factory/scripts/train.py` (`_train_begin()`, `way_refusal()`),
  `plugins/factory/scripts/landing.py` (`_relanded_by_person()`), `tests/test_train.py`,
  `tests/test_land_pr.py` and the other tests that begin a person's train with no question recorded,
  `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md`, `docs/REFERENCE.md`.
- **Downstream:** every host's `/sdlc-factory:land`, whose question is always recorded before it is
  asked, so its usual path doesn't change. `signals=` isn't in any release yet.
- **Contracts:** the landing's WAIT. What it approves and when stay as they are; the script now
  enforces it.

## Constraints

- The refusal comes before the base is pulled and before any state is written.
- `read_shown()` itself still never refuses: only `--begin --by person` does.
- A change the marshal added mid-train (`joined`) keeps its own rule in `_relanded_by_person()`.
- The gate must not get noticeably slower: a test that needs a recorded question writes the record
  directly, and doesn't run `land-check --asking` for it.

## Open questions

None.

## Approach

1. **One reading of the batch.** Take the comparison `way_refusal()` makes between the changes named
   and the record's `batch` into one helper, and use it for both. In `_train_begin()`, for
   `--by person`, refuse after `way_refusal()` and before the pull when a change isn't covered, or
   there is no record. A missing record refuses, as it does for `--way direct` today. The landing
   skill always records its question first, so this stops only a landing started by hand or after
   the record failed to write, and asking again fixes both.
2. **Rewrite a person's earlier signals too.** `_relanded_by_person()` also matches `by=person`. It
   amends only when the text would change, since close runs it again on a rerun. This replaces the
   last sentence of 817's R6, that `signals=` is never rewritten where `by=` isn't. A change retaken
   by an `auto` or `autopilot` train keeps its earlier line, as now.
3. **Tests.** Begin with a change outside the batch, with a subset of it, with no record, and with an
   unreadable one. The cases in `test_begin_by_person_records_the_kinds_its_question_showed` that
   expect a begin with no covering record become refusals. A person, put back, person landing ends
   with the second landing's signals, and a second run makes no new commit.
4. **Docs.** One sentence each in the factory README and the land skill on the refusal, and in
   REFERENCE.md on a relanded change's `signals=`.
