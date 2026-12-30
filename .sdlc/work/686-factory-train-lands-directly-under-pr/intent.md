---
id: 686
slug: factory-train-lands-directly-under-pr
tier: 2
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T03:26Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-8
depends_on:
serves: [O3]
origin: self
---

# 686 — A factory train may land directly under land = "pr"

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 682, an account at or above the base branch's `[git] direct` role may answer `/sdlc:close`
with `yes, land it directly`: close pushes the change's `Close` commit to the remote's base and
only then finishes locally (`closing._land_direct()`, `_push_direct()`, `_finish_direct()`). That
answer exists only in a close by hand. A factory train under `[git] land = "pr"` always proposes:
`landing._pr_propose()` runs `sdlc.py close` with no `--way`, each change waits on its pull
request, and the train goes on only once GitHub has merged it.

The person's case, from the design discussion of 2026-12-30: the owner of a mixed repo lands
through factory trains, so a direct landing that works only by hand leaves them on pull requests
for every change the factory builds. "A direct train is useful for me."

What the factory has today to build it from:

- The landing way is read from config again at every close (`landing.py`'s close step follows
  `close --check`'s `land`); nothing in the train's state says which way its yes chose.
- The landing question (`landing.land_question()`) has no answer that names a way, and its dialog
  is already full at four answers.
- Under `pr`, `landing.pr_refusals()` requires the local base to equal the remote's at
  land-check, at begin and at each proposal.

## Outcome

- Under `land = "pr"` with `[git] direct` set, `/sdlc-factory:land`'s question offers an account
  that qualifies one more answer, which lands the batch directly. Every other account, and every
  repo with the key unset, sees today's question, word for word.
- A train begun on that answer records the way in its state, and each of its closes lands
  through core's own direct landing (`sdlc.py close --way direct`, with the key `close --check`
  printed): pushed to the remote's base first, then finished locally. No pull request is opened,
  and the train doesn't wait on GitHub between changes.
- Only a person's chosen yes lands directly. A batch that approves itself, a change the marshal
  adds, and autopilot always propose, and the direct way with `--by autopilot` or `--by auto` is
  refused in code.
- A direct close that GitHub refuses, or that loses a race for the remote's base, leaves nothing
  half done and the train says why and the way on.
- Each change landed this way carries `Sdlc-LandedVia: way=direct`, as a direct close by hand
  does, so `status`, the board, release and the retrospective read it as landed.
- Tests show each case without reaching GitHub.

- **Moves O3:** an owner on a pull-request repo lands a factory batch in one run, with no wait
  on merges they would approve themselves.

## Adds or removes

It adds one answer to the landing question, one field in the train's state, and the `--way` and
`--approved` flags on the train's close call. It adds no landing code of its own: the push, its
refusals and the local finish are core's, from 682. Removing something wouldn't do: the factory
has no path today that reaches core's direct landing.

## Affected

- **Area:** the factory's landing (`plugins/factory/`), and the land skill.
- **Files & components:** `plugins/factory/scripts/landing.py` (`land_question()`, `pr_refusals()`,
  the close step, `_pr_propose()`), `plugins/factory/scripts/train.py` (`_train_begin()`, the
  train's state), `scripts/run_records.py` if a table gains a state or a guard,
  `plugins/factory/skills/land/SKILL.md` and `pr.md`, the factory README, `docs/REFERENCE.md`,
  AGENTS.md's landing paragraphs, and their tests.
- **Downstream:** anyone landing factory trains on a `land = "pr"` repo. A repo with `[git]
  direct` unset must see no change.
- **Contracts:** *Only the named steps push* (the factory never pushes; core's `_push_direct()`
  does); the factory commits only through `sdlc`'s own `ship` and `close`; `Sdlc-Landed: by=auto`
  and `by=autopilot` rules; a WAIT's dialog has two to four answers; `TRAIN_LIFECYCLE` and
  `MEMBER_LIFECYCLE` declare a train's states and guards.

## Constraints

- The factory runs no git push and no network git call of its own: every direct landing is
  `sdlc.py close`'s.
- The key and the role are read by core, from the base branch, never from a change's own config.
- Autopilot never lands directly, and no self-approved batch does.
- A train under `land = "local"`, and one under `pr` on the plain yes, behave exactly as today.

## Open questions

- ~~How does the question offer the direct answer when its dialog already has four: as a typed
  answer, or in place of one of the four?~~ Resolved: in the dialog, by the existing rule that
  puts `yes` answers first; `leave one out` becomes typed (spec R3).
- ~~Is the way taken at `train --begin`, written into the train's state and passed to each
  close?~~ Resolved: yes, and tied to the question that was asked (spec R5 to R8).
- ~~When a direct close's push loses the race for the remote's base mid-train: restack and gate
  again on the fetched tip as a counted move, or stop for the person?~~ Resolved: stop; the
  rerun after a pull counts the move (spec R12).
- ~~Is the account's role read once for the train, at the question, or again at each close?~~
  Resolved: at the question, at begin, and by core at each close (spec R1, R6, R9).
- ~~Does `pr_refusals()` still hold between a direct train's closes, given each close pushes
  before anything local moves?~~ Resolved: yes; an interrupted close goes to close's own record
  first (spec R11, Design).
