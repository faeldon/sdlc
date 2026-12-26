---
id: 580
slug: far-behind-conflict-to-the-resolver
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T00:53Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-6
depends_on:
serves: [O3]
origin: self
---

# 580 — A far-behind change's conflict at train --begin goes to the resolver

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`train --begin` brings each change at least `[land] behind` commits behind the base branch up to
date before the first stack, by `fresh`'s own move (`_bring_up_behind()`,
`plugins/factory/scripts/train.py`, 415). When git can't settle the move's conflict, the change is
left out of the train from the start, ejected with cause `refusal`, "never resolved by an agent",
and the landing's question says so (`BEHIND_SAID`, `landing.py`: "a conflict git can't settle left
out for you to resolve by hand"). The person then resolves it by hand with `sdlc.py resolve` or
`/sdlc:ship`, and lands the change with a second landing question.

A conflict met later, while stacking one change on another, isn't treated that way: it goes to the
train's resolver agent (`agent --task train-resolve`, then `resolve --continue`), and every
reviewer at the run's depth reviews the resolution again before the change closes. Both are the
same kind of conflict, a change's work against code that landed after it was built, and the
person's yes already covers the second.

Seen on 2026-12-26: 555 was 28 commits behind the base branch and conflicted in
`tests/test_autopilot.py`, so begin left it out. The conflict was a plain one (keep 555's new
assertions and the base's newly added test), and it was resolved by hand and landed later the same
day, behind a second question. The person's view: a landing yes "also means patch whatever conflict
resolution happens".

## Outcome

- A far-behind change whose conflict git can't settle at `train --begin` stays in the train. Its
  conflict goes to the train's resolver, as a conflict met while stacking does, and the resolution
  is reviewed again by every reviewer at the run's depth before the change closes.
- It is left out only when the resolver can't settle it, or its review of the resolution doesn't
  pass: then it is put back with why, and shows under Needs you with its way on (bug 2026-12-26-4's
  need, where that has landed).
- The landing's question and details say that a far-behind change's conflict is resolved by the
  landing agent and reviewed again, in place of "left out for you to resolve by hand"; the
  `behind` signal still shows, so the person sees which changes are far behind and in what paths.
- A far-behind change git can bring up to date is brought up as today, with no agent.
- **Moves O3:** a far-behind change with a conflict lands behind the one landing question, not
  after a hand resolution and a second landing question.

## Adds or removes

Adds the resolver to begin's far-behind path, which removes the left-out-for-the-person case that
path has today. Removing the begin move altogether, so a far-behind change's conflict is met only
at its first stack, where the resolver already runs, would do the same with less code; 415 added
the move so git settles what it can once, before the stack, and whether that still earns its place
is this change's first open question.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/train.py` (`train_begin`, `_bring_up_behind()`,
  the train's reading and steps), `landing.py` (`BEHIND_SAID`, the question and details),
  `scripts/run_records.py` (`TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE`, if a step or state is added),
  the land skill and its `resume.md`, the factory README, `docs/REFERENCE.md`, the tests in
  `tests/test_train*.py` and `tests/test_landing*.py`.
- **Downstream:** every factory landing with a far-behind change; the board and `status`, which show
  a train's steps and its put-back changes.
- **Contracts:** a skill's WAIT, what it approves (`.sdlc/SDLC.md`, always Tier 2): the landing's
  question; the lifecycle tables; "no agent commits": the resolver edits only the conflicted files,
  and the script continues the rebase.

## Constraints

- The resolver edits only the files the conflict names, and commits nothing; the script continues
  the rebase, as at the stack step.
- A resolution is reviewed before the change closes, at the run's depth, as at the stack step.
- A begin killed part way still leaves the record `--stop` and the person can use (422): each
  far-behind change's undo is written before its branch moves.
- Autopilot's landings behave the same: the resolver at the stack step already runs under them.

## Open questions

- ~~Keep begin's move and hand its conflict to the resolver there, or drop the move for a change git
  can't bring up and let its first stack meet the conflict, where the resolver already runs?~~
  Resolved: drop the move for that change alone; its first stack meets the conflict (spec R1–R2).
- ~~At begin the change's work is uncommitted (`fresh` sets it aside as a temporary commit); can the
  resolver run on that rebase as it does on a stacked commit, or does the change need its landing
  commit first?~~ Resolved: it needs its landing commit first; the conflict waits for `commit` and
  `stack` (spec, Alternatives rejected).
- ~~Does a resolution made at begin count as "a resolved conflict no reviewer has seen" for the
  question's signals, or is it only ever made after the yes, so the signal never applies?~~
  Resolved: it is only made after the yes, at the stack, and reviewed in that landing round (R3).
