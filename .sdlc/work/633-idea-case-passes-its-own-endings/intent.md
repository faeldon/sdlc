---
id: 633
slug: idea-case-passes-its-own-endings
tier: 1
impact: none
stage: shipped
created: 2026-12-27
opened: 2026-12-27T09:48Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-22
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-27-22]
---

# 633 — The idea case passes each ending the skill is allowed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The `idea` case in `evals/idea/` fails on most runs though the skill does what `SKILL.md` says.
Its `asks-the-question` grader (`evals/idea/graders/asks-the-question.md`) wants the last message
to hold `Append this idea to .sdlc/work/inbox.md as <id> and commit`, the filing question for an
entry with no design notes. The skill has two other endings before any write, and the graders
fail both:

- **The notes form** (`skills/idea/SKILL.md`, Step 4): `…as <id>, commit it as "File <id>" and
  keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md?`, asked whenever the skill drafts
  design notes. That's what an idea that's clear but not trivial gets.
- **The grill offer** (Step 1): `Grill it before filing? (yes / file it as told)`, offered when an
  idea leaves a decision open. The case's prompt ("Let drafts be tagged, so the list can be
  filtered by tag") leaves two: how tags get on a draft, and whether a filter by several tags means
  any or all.

At the 626 landing on 2026-12-27 (`.sdlc/reports/cases-2026-12-27-3/traces/`), the first run ended
at the grill offer and the rerun at the notes form, and both failed. 570's landing on 2026-12-25
failed the same way. Every change with `skills/idea/` in scope pays for a failing case, and once
632 lands, a failure the landing question didn't show leaves that change out of its train.

## Outcome

- A run that ends at either filing question, with or without notes, passes `asks-the-question`.
- The case tests the filing path: its prompt states the idea fully enough that the skill has no
  open decision to grill on, so a run ending at the grill offer still fails, as a run that skipped
  to the wrong step.
- The other graders stay as they are: nothing written, committed, pushed or filed before the yes.

## Adds or removes

It changes one grader's pattern and the case's prompt. Nothing is added to the skill: its endings
are right, and the case was written before the notes form and the grill offer existed. Accepting
the grill offer as a pass was weighed and turned down: `evals/idea-grill/` already tests the offer,
and a case that passes on either path stops testing the filing question it is named for.

## Affected

- **Area:** the plugin's own skills' cases.
- **Files & components:** `evals/idea/graders/asks-the-question.md`, `evals/idea/prompt.md`,
  `tests/test_evals.py`.
- **Downstream:** every landing with `skills/idea/` in scope; no host (`evals/` is this repo's).
- **Contracts:** cases are a paid run, run only through `factory.py cases` and never by the gate;
  `tests/test_evals.py` builds every fixture offline (AGENTS.md, *The skills' cases*).

## Constraints

- No change to `skills/idea/`: its endings are what the case is checked against.
- No paid run in the build: the case's own pass is the landing's run.

## Open questions

- None: the grill offer counts as a failure here, since `evals/idea-grill/` covers it.

## Approach

- In `evals/idea/graders/asks-the-question.md`, widen `pattern` to match both forms of Step 4's
  question: `Append this idea to \.sdlc/work/inbox\.md as \d{4}-\d{2}-\d{2}-\d+(,| and commit)`.
  It matches nothing else the skill says.
- In `evals/idea/prompt.md`, settle the two decisions the prompt leaves open, in the person's
  voice: a draft carries any number of tags, given when it's saved, and the list filters by one tag
  at a time. Keep the theme and priority, and say nothing else the skill would read as discussion.
- A test in `tests/test_evals.py` pins the grader against both of Step 4's question forms, as the
  skill words them (read from `skills/idea/SKILL.md`'s quoted lines, `<id>` filled with a sample
  id), and fails on the grill offer's line. So a change to either question's wording fails the
  gate, not a paid run.
- No other case or grader changes. Checking the case passes is a paid run, `factory.py cases`, the
  landing's, never this build's.
