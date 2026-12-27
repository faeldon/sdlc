---
id: 604
slug: marshal-adds-ready-changes
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:21Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-26-8
depends_on: [596]
serves: [O3, O6]
origin: self
---

# 604 — The marshal adds ready changes with no signal to a train under way

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A landing train (`plugins/factory/scripts/train.py`) lands exactly the batch `train --begin` was
given. A change that becomes ready while the train is under way waits for the next landing, a
second question, though often it would have landed without one. The person asked that the marshal
(596, the agent that plans the train and rules on its patch rounds) be able to "bring in changes
that are also ready to land". The limit, agreed in the same discussion: the person's yes approved a
specific batch on terms they saw, which is the plugin's main promise, so only a change with no
signal, one that would have landed without asking under `land.auto`, may join a train the person
didn't name it in.

## Outcome

- The marshal's plan, at any ruling after `train --begin`, may add a ready change the batch didn't
  hold, and only one `land-check` reads as clear (no signal: no sensitive path, no person's step,
  no assumed decision, no ESCALATE, and the rest `clear` counts).
- A ready change with a signal is never added: the marshal proposes it for the next landing, and
  the train's report and `status` say so.
- `train --run` checks each addition before it acts, as it checks the marshal's order: the
  change's dependencies, the batch limit (`land.batch`) and its signals, read afresh by
  `land-check`. An addition that fails a check is refused, with why, and the train goes on without
  it.
- An added change's commit says it joined mid-train (`Sdlc-Landed: by=auto`, as a clear batch's
  does), never `by=person`, since the person never saw it.
- Adding re-stacks and re-gates the tip as a base move does; tests drive an addition, a refused
  addition and a proposal through a fake marshal.
- `./check.sh` passes.

## Adds or removes

Adds one kind of ruling to the marshal and its check in `train --run`. Removing something would
not do it: the batch is fixed by design, and widening it is the point. Kept as a second step after
2026-12-26-7 (596), because adding mid-train re-stacks and re-gates the tip, the riskiest part,
and the first step shows whether the marshal's calls are good.

## Affected

- **Area:** the landing train and the marshal agent.
- **Files & components:** `plugins/factory/scripts/train.py`, `plugins/factory/scripts/landing.py`
  (`land-check`'s clear reading), `plugins/factory/agents/marshal.md`, the factory README's
  landing steps, their tests.
- **Downstream:** every landing train; the person, whose landing may now close a change they never
  named.
- **Contracts:** the landing approves itself only when no change carries a risk signal
  (`Sdlc-Landed: by=auto`); `train.py` is a `[review] sensitive` path; one train and one loop at a
  time; every step is the script's, recorded and resumable.

## Constraints

- A change with any signal never joins a train it wasn't approved into.
- With `land.auto` off, nothing is added: the person's yes is the only way in.
- The batch limit holds across additions.

## Open questions

- ~~With `land.auto` off on the base branch, does the marshal still propose additions for the next
  landing?~~ Resolved: yes, as proposals only, through the `auto_off` signal (spec R3, R4).
- ~~Does an added change wait for the current tip's gate, or join at the next re-stack?~~ Resolved:
  it joins on top at the reading that settles the call, with no gate in flight then; the old tip's
  gate stands and the new tip is gated (spec R9).
- ~~Which changes may the marshal consider: every change `ready` lists, or only those the person's
  open instructions don't hold back?~~ Resolved: `ready`'s list now, less those ready at begin, those
  the train holds, those with a landing commit, and any an open instruction line names (spec R2).
