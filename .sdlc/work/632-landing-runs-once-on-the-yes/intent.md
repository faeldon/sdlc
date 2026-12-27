---
id: 632
slug: landing-runs-once-on-the-yes
tier: 2
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T09:33Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-27-20, 2026-12-27-21]
depends_on:
serves: [O3]
origin: host
fixes: [2026-12-27-21]
---

# 632 — The landing's one yes runs its cases and checks once, on the tree that lands

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc-factory:land` asks the person more than once for one landing, and runs paid work twice,
because of where Step 3 and `cases.md` put each run against `train --begin`'s bring-up:

- **The skills' cases (2026-12-27-20).** `skills/land/cases.md`, Step 1, runs a change's cases
  before the landing question, so its yes approves what they did. The run is paid, so it waits on
  the harness's prompt, and in auto mode, which raises none, the supervisor asks a question of its
  own first. At the 626–630 landing that was two questions for one landing: "run the cases?",
  then the landing question, which already showed "⚠ A paid run: the skills' cases run, at most
  $5". The person: "landing should run evals/cases when i say yes during landing, it should be
  part of my yes."
- **A far-behind change's acceptance checks (bug 2026-12-27-21).** Step 3 runs `factory.py accept`
  before `train --begin`, and `--begin` then brings a change `land-check` marks `behind` up to date
  (`_bring_up_behind()`, 415), so the land-accept record no longer covers the tree
  (`landing._land_readiness()` puts `accept` in the commit step's `before` whenever
  `_accept_state()` isn't PASS). `train --run` stops at its first `commit`, and the person approves
  `accept` again. A check that is a paid build bills twice. A far-behind change whose checks
  precheck had already `passed` stops the same way. Seen in a host's landing on 2026-12-27.

## Outcome

- A batch with skills' cases in scope is asked one question: the landing question, which shows the
  cases and their cap. Its yes runs them; nothing asks before it.
- A case that fails, hits the environment, is inconclusive or is skipped after that yes never lands
  approved unseen: that change is left out of the train with the result and the way on
  (`/sdlc-factory:land <NNN>`, which shows it and asks), and the rest of the batch lands. A change
  whose cases were already noted before the question (an earlier landing's run) is shown and
  approved as today.
- Each acceptance check runs once per landing on the tree that will be committed: for a change
  `--begin` brings up to date, after the bring-up, so `train --run` never stops at `commit` for an
  `accept` the yes already covered. One harness prompt per run, as today.
- No check or case runs before the yes, and none runs twice for one landing, a change put back
  and landed again aside.

## Adds or removes

It reorders what the landing runs after its yes, and moves the cases' run from before the question
to after it, with the one rule that keeps a failure from landing unseen. It removes a question
rather than adding one. Prescription in the skill is the order of three commands; the rule that a
change whose cases failed unseen is left out belongs in the script, at `--begin`, where the
landing's recorded question (`LAND_SHOWN`) says what the yes saw, so a skill that misorders the
steps still can't land one. Running the cases before the question with no prompt was turned down
(it spends money with no yes), and so was approving failures unseen (the yes would approve results
nobody read, which is why cases run first today). Bringing a far-behind change up before the
question was turned down too: it's a write before the WAIT, and the bring-up is part of what the
yes approves.

## Affected

- **Area:** the factory's landing: its skill, its cases side file, and the train's begin step.
- **Files & components:** `plugins/factory/skills/land/SKILL.md` (Steps 1–3, the question's
  wording of the cases), `plugins/factory/skills/land/cases.md`, `plugins/factory/scripts/train.py`
  (`_train_begin()`, `_bring_up_behind()`), `plugins/factory/scripts/landing.py` (`land-check`'s
  question, `details` and `shown` for cases not yet run; `write_shown()`), the factory README's
  landing section, `tests/test_skills.py`, the landing and train tests, `evals/` cases for the land
  skill if any pin the order.
- **Downstream:** every host whose factory lands changes with cases in scope or far behind its base.
- **Contracts:** the land skill's WAIT (what its yes approves, and when: Tier 2 by this repo's
  process doc); cases are a paid run and run only through `factory.py cases`, never in a rule
  (`run-cases` never in `ALLOW_RULES`); `accept` runs only through `factory.py accept`, behind the
  harness's prompt; the train's `checks_sha` is still the file the yes covered; `--eject`'s
  pre-train commit is unchanged.

## Constraints

- The cases still run once per change, never again once noted; the checks still run again as
  stacked, as today.
- `train --begin` keeps recording `checks_sha` and each change's undo before any branch moves.
- Autopilot's landing is unchanged: it never runs cases (`by=autopilot` never lands a change with
  `cases` in scope) and runs no person's checks.

## Open questions

- ~~Where do the cases run after the yes: in Step 3 before `train --begin`, or after the bring-up,
  on the tree that lands?~~ Resolved: before `train --begin`, on the tree as built, so `--begin`
  can leave a change out before its branch moves; the commit step's refusal covers a late run
  (spec R6, R7).
- ~~Does `--begin` leave out a change whose cases failed unseen, or does the skill drop it from
  `--begin`'s list itself?~~ Resolved: the script, at `--begin` and again in `_land_readiness()`,
  read against `LAND_SHOWN` (spec R6, R7).
- ~~Does a landing with `clear` true ever have cases in scope?~~ Resolved: no; cases due and not
  noted are a signal, so `clear` is false (spec R9).
