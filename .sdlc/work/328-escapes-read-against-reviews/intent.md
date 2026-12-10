---
id: 328
slug: escapes-read-against-reviews
tier: 1
impact: none
stage: shipped
created: 2026-12-10
opened: 2026-12-10T07:24Z
updated: 2026-12-10
shipped: 2026-12-10
idea: 2026-12-07-6
depends_on: []
serves: [O6, O4]
origin: self
---

# 328 — Why the last window's escapes got through review, and what the review doc should watch for

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective of 2026-12-07 counted 20 escapes in 51 changes (0.39 per change, against 0.09
over the 34 before), 16 of them on factory changes, and every change in the window was a factory
change. 216's and 244's reviews held findings on the escaped bugs' paths (7 and 5) that were let
through, and 244 and 249, both evidence work, let three escapes through each. Over the same window
the questions the person answered per change fell from 1.09 to 0.29, and Claude Code (2.1.311 →
2.1.323–2.1.332) and the plugin (1.10/1.11 → 1.12) both moved underneath.

The retro could only say the rise is real and that its cause is unknown. It recommended matching
each escape against the review of the change it escaped from before taking away any more
questions, and restoring the questions that were catching problems. Nobody has done that reading,
so O6's guardrail (a factory change escapes no more often than one built by hand) is failing with
no known cause, and `.sdlc/REVIEW.md`'s *The ways this repo's code fails* names no class for the
failures that keep coming back.

## Outcome

- The change's `notes.md` holds the reading: for each escape the 2026-12-07 retrospective counted
  (a bug filed in its window whose `Introduced by:` names a change, as `retro`'s `escapes()` counts
  them, the 9 it couldn't trace listed apart), the change it escaped from, its tier and depth, and
  what that change's review rounds held on the bug's paths: a finding that named it and how it was
  answered (kept and fixed, dropped by the arbiter, settled, recorded, minor, carried as a nit or
  an undone note), a finding nearby, or none.
- The reading answers the seed's three questions with counts, each with its `n`: how many escapes
  a review had already found and let through, and by which answer; whether the changes with
  escapes were asked fewer questions than those without; and whether the escapes cluster by Claude
  Code or plugin version once a change's age is set aside.
- Each failure that recurs (two escapes or more of one kind) becomes a bullet under *The ways this
  repo's code fails* in `.sdlc/REVIEW.md`, worded as the bullets there are (what goes wrong, where,
  what to look for), never naming a change by its number alone. A kind seen once is said in the
  notes and not added.
- What the reading recommends beyond the review doc (a question restored, an arbiter rule, a
  reviewer's prompt, a retro figure) is an undone item in `notes.md`, so the landing carries each
  forward as a seed; this change edits no code, skill or agent.
- **Moves O6:** the factory's escape rate has a known cause, and its reviewers are told to look for
  it.
- **Moves O4:** a retrospective's finding is followed by evidence, not left as a guess.

## Approach

Read, don't build. The escapes come from history: each `[bug]` entry filed between the
retrospective of 2026-11-22 and that of 2026-12-07 (its `File <id>` commit on `main`), with its
`Introduced by:` line, as `scripts/retro.py`'s `escapes()` reads them. Each introducing change's
review is in its own commit (`git show <change commit>:.sdlc/work/NNN-slug/...`): its
`reviews/round-*/<role>.md`, `verified.md`, `decision.md`, `decisions.md`, `notes.md` and, for one
shipped by hand, `findings.md`; its question counts and the versions are its `Close` commit's
`Sdlc-*` trailers. Run nothing that writes: `git log`, `git show` and the read-only `sdlc.py`
commands only, never `retro` itself, which writes its report.

Write the reading in `notes.md` as one table (escape id, bug title, introducing change, tier,
depth, the finding on its paths and its answer) and then the three answers with their counts. Add
the recurring classes to `.sdlc/REVIEW.md` alone; `guide/review.md` is the plugin's guide for
every host and stays as it is (an improvement any repo could use is a seed, not this change's
edit). Ticked items in `notes.md` are what this change did; each unticked one is a recommendation
for the landing to file.

Out of scope: changing any reviewer, arbiter or approver prompt, any question rule, or `retro`'s
figures. Those are what the reading may recommend, each its own change.

## Open questions

- None.
