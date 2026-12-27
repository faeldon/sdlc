---
id: 596
slug: marshal-plans-the-train
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:19Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-26-7
depends_on: [581, 585, 590, 594, 607]
serves: [O6, O3]
origin: self
spec_hash: 76e0493034ada6af080ac9e8b0fded556873f8e2
---

# 596 — A marshal agent plans the landing train and rules on its patch rounds

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A landing train (`plugins/factory/scripts/train.py`) takes its batch in the order `land-check`
gives: a change after what it depends on, otherwise as listed. Every step after the yes follows a
fixed rule: stack, resolve, gate, bisect and eject the change at fault, review, close. Once 581
lands, the landing's yes also covers patch rounds, so a change put back for a fix can be patched
and come back into the train.

Fixed rules can't see the failures that span changes:

- A's patch breaks B, and B's patch breaks A, round after round.
- A resolution is patched again and conflicts the same way.
- A large or risky change sits low in the stack, so a red tip blames whatever stacked after it.

Today the train either goes round such a loop until a per-change limit stops it, or stops for the
person on the first failure a rule doesn't cover. Neither is the call the person would make:
usually, land the rest and put back the one that can't land.

- **Moves O6:** a landing the person approved finishes on their terms, with the cross-change calls
  made by a judge whose every ruling is recorded and checked, not by a loop limit.
- **Moves O3:** fewer landings stop for the person on a call the records already answer.

## Outcome

- A new read-only agent role, `marshal`, with its own `plugins/factory/agents/marshal.md` and its
  own model in `[models]`. It never edits, commits or runs a step.
- **It plans the order** at `train --begin`: changes others overlap first, large or risky ones
  last, dependencies kept. `train --begin` checks the plan against `depends_on`, the batch limit and
  each change's signals, and falls back to `land-check`'s order on a plan that fails a check,
  saying why.
- **It rules on the train's next step:**
  - before every patch round past a change's first;
  - when the records show a loop. The script records, for each failure, which change's patch came
    before it and which change it hit, and calls the marshal on a repeated pair;
  - before a resolution is patched again.

  Its answer is one of `CONTINUE`, `PUT BACK <change>` (with why), `STOP` (for the person, with
  why), or a new order. `train --run` acts on it only after the same checks, so every step is still
  the script's, recorded and resumable.
- Each call is a fresh session that reads the train's records (its earlier plans, each failure and
  who broke whom) and the open instruction lines (`instruct --list`). The records are enough to
  rule again from scratch.
- Its goal, said in its prompt: land every change the yes covers that can land on its terms, put
  back what can't with why, and stop for the person when the call is theirs. Never "land the batch"
  at any cost.
- Its rulings carry `Sdlc-Role` lines, so the retrospective measures it like any role.
- The factory README names it among the roles and in the landing's steps.
- Tests drive each ruling through a fake marshal, and a plan that breaks a dependency or the batch
  limit is refused.
- `./check.sh` passes.

## Adds or removes

It adds an agent role and the records it reads. The judgement it takes over is now either a loop
limit or a stop for the person. The approver was weighed for the job and turned down: it
recommends only, while the marshal's rulings are acted on with no question; and a separate role
gets its own model and its own measure. Leaving the per-change limits alone does nothing about
loops across changes, which is the case this is for.

## Affected

- **Area:** the factory's landing train.
- **Files & components:**
  - `plugins/factory/scripts/train.py`: `train --begin`'s order, the loop's steps, the failure
    records;
  - `plugins/factory/scripts/factory.py`: `ROLES`, the models, `agent --task marshal`, and
    `STEPS`;
  - `plugins/factory/scripts/patch_round.py`, as 581 leaves it;
  - `plugins/factory/agents/marshal.md`;
  - `plugins/factory/README.md`, *Mechanism* and the landing's steps;
  - `plugins/factory/skills/land/SKILL.md` and `resume.md`, where they list the loop's steps;
  - tests (`tests/test_train*.py`, `tests/test_patch_round.py`).
- **Downstream:** every host that lands factory changes as a train.
- **Contracts:**
  - agents that judge have no Write, and no agent commits;
  - `train.py` and `landing.py` are `[review] sensitive`;
  - a record is a verdict only while the records ledger vouches for it (`vouched()`);
  - `train --cancel` still stops the loop between steps;
  - autopilot's landings follow the same checks.

## Constraints

- The marshal never widens the yes: it can't add a change, approve a signal or skip a gate. Adding
  ready changes mid-train is 2026-12-26-8's.
- A plan or ruling that fails a check is never acted on. The train falls back to today's rule, or
  stops, saying why.
- With no marshal reply (the agent failed or timed out), the train behaves as today.

## Open questions

- ~~Is the marshal called on every train, or only on a batch of two or more?~~ Resolved: only while
  two or more changes are live (spec R5).
- ~~What does the script count as a loop: the same (patcher, broken) pair twice, or any change
  failing three times?~~ Resolved: the same (patcher, broken) pair twice, the two changes different;
  581's per-change halts unchanged (spec R8 (b), R9).
- ~~Which model by default?~~ Resolved: opus, overridable by `[models] marshal` (spec R1).
- ~~Is resuming the marshal's session allowed as a speed-up?~~ Resolved: not built; every call is a
  fresh session, so the records alone carry each ruling (spec R3, Alternatives rejected).
