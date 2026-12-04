---
id: 264
slug: mend-spent-way-on
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:45Z
updated: 2026-12-05
shipped: 2026-12-05
idea:
depends_on:
fixes: [2026-12-04-42]
serves: [O6]
origin: host
---

# 264 — A stop whose one mend is spent offers a way on that moves the run

## Problem

When a role's one mend is used and its reply still fails the evidence check (or any check a
mend answers), `verdicts` in `plugins/factory/scripts/factory.py` names the stop's way `rerun`,
and `runs/stopped.md`, the board and `status` tell the person to "fix its cause, then
/sdlc-factory:build NNN". But a rerun reads the same reply file and stops on the same problems:
`runs/mended` already records the mend, and nothing writes the reply again, so `rerun` can never
move the run on. The person's only ways forward are to ship by hand or to edit a run record no
one should edit.

A host hit this twice: one change was shipped by hand, and another is stuck. On 2026-12-04 the
same dead end ejected 254-stopped-run-assumed-decisions from a landing train, its landing
behaviour check's reply unreadable after its mend (bug 2026-12-04-40), leaving the person the
choice of leaving the change out or stopping the train.

## Outcome

- A stop that a rerun can't clear never names `rerun`. When the stop is a reply still unreadable
  after its role's one mend, the way on is one that moves the run: either a person-approved
  fresh session of that role for that round (written over the reply, once more), or `ship`,
  named plainly as the only way.
- `runs/stopped.md`, the board and `status` say that way on, in words the person can act on.
- A landing round's mend-spent stop offers the same, so a train isn't left choosing between
  ejecting a correct change and stopping.
- Every other stop's way is unchanged: `mend` while a mend is left, `parked`, `ship` after a
  commit, and `rerun` where a rerun really can clear the cause.
- Tests fail if a mend-spent reply stop still names `rerun`, or if the new way can be taken more
  than the spec allows.
- **Moves O6:** a stopped factory run always has a way on that works.

## Constraints

- No agent edits a review, verification or decision another agent returned, and the supervisor
  never writes one (AGENTS.md, *The factory*). A fresh reply comes from a fresh session of that
  role, never a hand edit.
- A fresh session is a paid run, so taking it is the person's call, behind a question; the run
  never takes it unasked.
- `verdicts` decides from the rounds alone (`runs/mended`, the vouched records); whatever marks
  the person's choice is a record it can read the same way.

## Open questions

- ~~A fresh session of the role, or `ship`, or both, offered as the way on?~~ Resolved: both, in
  order: one `reask`, then `hand` (spec R1, R3).
- ~~How many fresh sessions a role gets in a round, and does a landing round share the count?~~
  Resolved: one per role per round; a landing round has its own (spec R3, R8).
- ~~Does `/sdlc-factory:build NNN`'s rerun ask the question, or a new step such as `reask`?~~
  Resolved: the rerun's existing WAIT names the reask (spec R12, R13).
- ~~261 and 263 also edit build's `SKILL.md` and `factory.py`: which goes first?~~ Resolved: both
  have landed.
