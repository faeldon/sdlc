---
id: 651
slug: reviews-run-where-they-catch
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T02:43Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-13
depends_on: [648]
serves: [O5, O6]
origin: self
---

# 651 — Reviews run where they can catch something

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Some of the factory's reviews run on every change whatever the change gives them to catch, and in
the records of 556-644 (2026-12-28) they caught almost nothing:

- The landing round's behaviour review (`land_verdict()`, `plugins/factory/scripts/landing.py`,
  `wanted = ... else ["behaviour"]`) asked for changes once in 81 runs: 642's land-1, a hollow
  acceptance check on a light change, after a clean rebase and a green tip. It runs even when a
  full-depth behaviour review already passed the same code and the rebase changed nothing.
- The ui and ux reviewers kept nothing in 38 runs; in 14-21 of them the screenshots didn't show the
  changed state at all.
- A patch round's review (`patch_review_due()`, `plugins/factory/scripts/patch_round.py`) runs the
  run's panel whenever a sensitive path or `[patch] review_lines` calls for it, and kept nothing in
  41 runs; it also runs on a gate-fault or empty round. One unreadable patch review opened 596 p2,
  which cost $28.79, more than all 41 together.
- At light depth, behaviour review caught nothing in 29 runs and test review nothing in 9; test's
  one catch in the window (614, a real R8 bug) was at full depth.

The saving is small, about $20-25 of $1,570 (1.5%) and about 50 minutes of landing time, but each
of these is a session and a wait that a change sits through for no finding.

## Outcome

- The landing round runs no behaviour review when every one of these holds: the rebase was clean
  (no resolved conflict), the tip gate passed on its first run, and a behaviour review ran at full
  depth in the build's last round. It still runs for a light change, where the round's behaviour
  review was skipped, and after any resolved conflict (every reviewer, as today).
- A patch round's review runs only the roles whose kept line or look the patch answers (the
  roles that raised what it builds), and none on a round that builds no answer (a gate-fault round,
  or one whose report changes no code).
- The ui and ux reviewers run only when the round's screenshots show the changed state, as the
  script can tell it; otherwise they are left out with that reason in the panel.
- Light depth runs no test review.
- Each trim is said where the panel is said (`start`'s preview, the landing's question, the
  board), so the person sees which reviews ran and why the others didn't.
- Tests fail without each trim, and with each a case where the review still runs.

## Adds or removes

Removes reviews in four places, each behind a condition the records show catches nothing; adds
the conditions. Dropping the landing behaviour review outright was turned down: its one catch came
on a light change, which keeps it. Asking scope questions at the build's WAIT instead was turned
down: only 2-3 of 16 ESCALATEs and 2 of 25 patch rounds were knowable up front.

## Affected

- **Area:** the factory's review panels: the landing round, patch rounds, the light depth and the
  ui/ux joining rule.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_verdict()`),
  `plugins/factory/scripts/patch_round.py` (`patch_review_due()`, `patch_reviews()`),
  `plugins/factory/scripts/factory.py` (`light_reviewers()`, `JOINING`, the shots), the factory
  README and `.sdlc/factory.toml`'s comments where they state the panels, and tests.
- **Downstream:** every factory change's review panel, the board's review column, the landing's
  question, autopilot's runs.
- **Contracts:** the landing approves itself only when no change carries a risk signal; a host's
  `[light] reviewers`, once set, is the host's; agents that judge have no Write.

## Constraints

- Lands after 648, which fixes the misread skip (2026-12-28-9), so no light change loses its only
  behaviour review by accident.
- A host that set `[light] reviewers` or `[patch] review_lines` keeps its choice.
- No trim where a full-depth review hasn't already read the same code.

## Open questions

- ~~Should ui and ux merge into one reviewer, as the entry says, or stay two run under the same
  condition?~~ Resolved: they stay two, left out together when the shots match (spec R13,
  *Alternatives rejected*).
- ~~How does the script tell the screenshots show the change?~~ Resolved: the shoot step had no
  base set, so the change shoots one before its first build and compares byte for byte (spec
  R12-R13).
- ~~Is light-depth behaviour review trimmed too?~~ Resolved: no; it stays (spec R9,
  *Alternatives rejected*).
