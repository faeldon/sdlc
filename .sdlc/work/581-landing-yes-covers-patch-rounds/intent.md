---
id: 581
slug: landing-yes-covers-patch-rounds
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T01:00Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-5
depends_on:
serves: [O3]
origin: self
---

# 581 — The landing's yes covers its patch rounds

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a landing train finds something in a change, the change leaves the train and waits for a
second yes. A landing review that keeps a finding, or a red landing gate the bisection lays on the
change, ejects it (`train --eject`, cause `review` or `gate`, `plugins/factory/scripts/train.py`).
The fix is then a patch round (`plugins/factory/scripts/patch_round.py`), which only the person's
yes to `/sdlc-factory:build NNN` opens (`patch_offer()`, `cmd_patch()`); after it, the change needs
`/sdlc-factory:land NNN` and its question again. That is two more stops for a change the person
already said yes to landing. On 2026-12-26, 576 was ejected by a red landing gate on its own test,
and its patch round needed the person's words and a second yes before it could land; its next two
round gates then went red on two unrelated flakes the builder fixed with no one's input.

This is by design since 456 ("Answers are built before landing, and the landing never edits
code"), which moved the landing's own fixes into patch rounds because code was being written after
the approver decided, inside a step whose question was about landing. The person's view is that a
landing yes means the batch lands, patches and conflict resolution included, and that a landing
shouldn't wait long: "when I say yes to landing, that also means patch whatever conflict
resolution happens".

A patch round's review also isn't sized to what it fixes: `patch_review_due()` reviews a round only
on a `[review] sensitive` path or past `[patch] review_lines`, so a small patch gets no review at
all, and no one checks that it answers the finding it was made for (576's 28-line patch on
2026-12-26).

## Outcome

- When a landing review keeps findings, or the landing gate's bisection lays a red tip on a change,
  the train runs a patch round on that change itself, behind the landing's one yes, with no second
  question: the kept lines or the gate record are the builder's direction. The change stays in the
  train and lands once the round is done and the tip is green.
- At most 3 such rounds per change per landing; past that, the train stops for the person, naming
  the change and its rounds. Gate fixes inside a round (`PATCH_FIXES`) don't count against it.
- The train stops for the person sooner on a loop its records show: the same test failing again
  after a patch, the arbiter keeping a finding it kept in an earlier round, or a patch undoing an
  earlier patch's lines.
- Each landing patch round is reviewed by the kind of change it makes: always by the reviewer whose
  finding it fixes, to confirm it's fixed; by the test, docs or code reviewer for what it touches;
  at full depth on a `[review] sensitive` path or past `[patch] review_lines`. The review runs
  beside the round's check, so the landing waits on whichever is longer, not their sum.
- A patch that changes the terms the yes showed (a new sensitive path or other signal, another
  impact, a requirement moved or dropped, a decision raised) stops for the person with what changed,
  as a new landing question would show it; nothing else asks again.
- The landing's question and details say that its yes covers these patch rounds, with the cap.
- Autopilot still never runs a patch round (`NO_PATCH_AUTOPILOT`); a patch round the person opens
  with `/sdlc-factory:build NNN` works as today.
- **Moves O3:** a change whose landing finds something lands behind the one landing question, not
  after a second build question and a second landing question.

## Adds or removes

Adds a patch step inside the train, a per-change round cap, three loop checks and a review sized by
the patch's kind. Removes the second yes from a landing that found something, and the eject-and-wait
it causes. It reverses part of 456's "the landing never edits code": the builder edits, as in any
patch round, under the train; the landing's own scripts still edit nothing. Keeping the eject and
asking faster (a question in the background) was weighed and set aside: the person's yes already
covers the batch, and the question would ask nothing the yes hasn't answered.

## Affected

- **Area:** the factory's landing train and patch round.
- **Files & components:** `plugins/factory/scripts/train.py` (the steps, ejection, the cap and the
  loop checks), `patch_round.py` (opening a round from the train, the review by kind),
  `landing.py` (the question and details, the terms compared), `factory.py` (`STEPS`, the agent
  tasks), `scripts/run_records.py` (`TRAIN_LIFECYCLE`, `PATCH_LIFECYCLE`), the land skill and its
  `resume.md`, the board's train and round rows, `docs/REFERENCE.md`, the factory README, AGENTS.md.
- **Downstream:** every factory landing in this repo and in hosts with the factory enabled; the
  board and `status`, which show a train's steps; the retrospective, which counts stops and rounds.
- **Contracts:** a skill's WAIT, what it approves (`.sdlc/SDLC.md`, always Tier 2); 456's "the
  landing never edits code"; `NO_PATCH_AUTOPILOT`; the lifecycle tables; `Sdlc-Landed:`.

## Constraints

- The landing's scripts still commit only through `sdlc`'s `ship` and `close`; only the builder
  edits code.
- A patch round under the train is recorded as the train's, so the retrospective can tell it from
  one the person opened.
- Autopilot's landings never run one.
- A rerun resumes a train stopped mid-patch from its records.

## Open questions

- ~~Does a landing patch round run as steps inside the train (the change keeps its place), or does
  the train put the change back and take it in again once its round is done?~~ Resolved: inside the train, in place, keeping the approved order (spec R1, R9).
- ~~A red tip the bisection lays on a change can be a flake outside its paths (576's two on
  2026-12-26): should the round fix it, or should the train run the gate again first?~~ Resolved: the round runs first; one that changes nothing gates the prefix once more (R10).
- ~~How are "the terms the yes showed" compared: by the landing question's recorded showing
  (`land-check --asking`'s record) for that change, part by part?~~ Resolved: by two `preflight` readings on the same stack, at the round's open and end (R13).
- ~~Does the cap of 3 count across a train's moves of the base branch, or reset with each?~~ Resolved: counted per train, not reset by a move (R11).
- ~~Which reviewer is "the one whose finding it fixes" for a gate-red round: the test reviewer?~~ Resolved: yes, the test reviewer, with the tip's gate again as confirmation (R7).
