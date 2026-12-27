---
id: 614
slug: train-patches-faults-together
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T13:29Z
updated: 2026-12-27
shipped: 2026-12-27
idea: [2026-12-23-21, 2026-12-26-25, 2026-12-26-37]
depends_on: [596, 604, 619, 620]
serves: [O6]
origin: self
---

# 614 — A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three places where landing costs more time, or more of the person's attention, than it needs to:

- **2026-12-26-37: a train patches one fault at a time.** When the tip gate holds faults from two
  live changes, the train patches the first, amends it, gates the tip again, and only then finds
  and patches the second. In the 585/590/594 train on 2026-12-26, 594's two failures were the same
  test ids that had ejected it from the train before, so they were knowable before the train began;
  running both patch rounds at once and gating once would have saved about 33 minutes. Parallel
  only pays when each fault is proven without a bisect (596's R24, the marshal's `FAULT` ruling with
  its `EVIDENCE:` lines), and the two rounds touch no common path; a conflict at the restack, or a
  red tip still holding either fault's evidence, has to fall back to today's one-at-a-time.
- **2026-12-26-25: an unreadable arbiter reply stops a train.** A train round whose arbiter writes a
  `verified.md` the script can't read stops the train (`cause` `patch`), where a landing round's
  `mend` asks the agent for its reply once more. Left undone by 581-landing-yes-covers-patch-rounds.
- **2026-12-23-21: a handback doesn't say whether to land now.** At handback (`stage NNN test`, and a
  patch round's `done`) the script prints only the run's cost. What *Landing now, or waiting* in
  `skills/status/factory.md` weighs (other changes within a step of ready and their steps, overlaps
  with them, the measured landing-gate time and the machine's load) has to be gathered by hand, so
  the call is easy to skip: on 2026-12-23, 539's patch round was reported ready alone while 541 was
  minutes from READY.

- **Moves O6:** a train spends less wall-clock on faults it can already name, stops for the person
  only where a reply truly can't be read twice, and the land-now-or-wait call is made from facts the
  script prints rather than ones the supervisor has to remember to gather.

## Outcome

- When two live changes in a train each have a fault proven without a bisect and their patch rounds
  touch no common path, the train opens both rounds at once, each on its own stacked tree, amends
  them in order and gates the tip once. A conflict at the restack, or a red tip still holding either
  fault's evidence, falls back to rerunning the later round on the new stack, one at a time; the
  worst case is today's cost plus one round.
- A train round whose arbiter reply can't be read asks the arbiter for it once more, as a landing
  round's `mend` does, and stops only if the second reply can't be read either.
- `stage NNN test` and a patch round's `done` print the facts *Landing now, or waiting* weighs: the
  other changes within a step of ready and their steps, the overlaps with them, the measured
  landing-gate time and the machine's load. They decide nothing; the supervisor and the person still
  make the call.
- Each is pinned by tests; `./check.sh` passes.

## Adds or removes

It adds a parallel path beside the train's serial patching, a mend the train round lacks, and facts
to a handback's output. Nothing underneath could be removed instead: the serial path stays as the
fallback, and the handback's facts are already computed by `status` and the factory's readers,
only not printed there.

## Affected

- **Area:** the factory's landing train and handback.
- **Files & components:** `plugins/factory/scripts/train.py` (round, amend and restack),
  `plugins/factory/scripts/patch_round.py`, `plugins/factory/scripts/factory.py` (`stage`'s
  handback output), `skills/status/factory.md` if its wording names where the facts come from, the
  factory README, and tests.
- **Downstream:** every factory landing train, and the supervisor's handback report.
- **Contracts:** `TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE` and `PATCH_LIFECYCLE` (states, moves and
  guards are declared there, never inline); a train patches in place (581), halting on a fourth
  round, a loop or new terms; each commit stands alone on the base branch as the train closes in
  order; `train.py` and `landing.py` are sensitive paths.

## Constraints

- Builds on 596's marshal and its `FAULT` ruling (R24): it can't start before 596 lands.
- A patch builder still builds on the base plus the changes below it in the train, never above.
- The parallel path is taken only when the script has checked both conditions; any doubt takes the
  serial path.
- The handback's facts are read-only and print within the time `stage` takes today.

## Open questions

- ~~Is "touch no common path" checked on the rounds' diffs alone, or also on the files each fault's
  evidence names?~~ Resolved: on the rounds' diffs alone, as both end and before any amend (spec R7).
- ~~Should the handback's facts also go to the board, or only to `stage`'s output?~~ Resolved: only
  `stage`'s and `patch-verdicts --record`'s output; the board is left alone (spec R13, R14).
- ~~With three or more faults, does the train run every independent round at once, or cap it at
  two?~~ Resolved: capped at two, `PAIRED_FAULTS` (spec R1).
