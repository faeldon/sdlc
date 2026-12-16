---
id: 406
slug: no-build-after-the-decision-goes-unreviewed
tier: 2
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:32Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-15-11
depends_on:
serves: [O6]
origin: self
closes: [369]
fixes: [2026-12-15-11]
---

# 406 — A build made after the approver's decision is never handed back unreviewed

## Problem

A factory run's approver wrote `DECISION: READY` while a builder's default decision was still
open (#369). The person then answered that default, and `factory.py agent <NNN> --task decided`
resumed the builder, whose report went to `build/round-2.md` and changed the build. The next
`verdicts` named `handback`, with no gate and no reviewer for round 2, because `decision.md` reads
as decided. The code that reached `stage: test`, and that the landing's question then called
reviewed, was never gated or read by a reviewer.

Two places let it through, both in `plugins/factory/scripts/factory.py`: `agent`'s guard for
`--task decided` (near `if task == "decided" and not decided:`) checks only that a decision id was
given, not whether the run already has a decision; and `verdicts` decides from the rounds and
`decision.md` alone, so a builder report written after the decision isn't seen as a new round
needing a gate, review and a fresh decision. `/sdlc-factory:decide`
(`plugins/factory/skills/decide/SKILL.md`) is the step meant for a default answered at
`stage: test`, and it records the answer without resuming the builder, but nothing stops the
build skill's `decided` step from running in its place once a decision is in.

## Outcome

- Once a run has a decision, no builder report can reach `stage: test` without a gate, every
  reviewer at the run's depth and a new decision on the build as it stands.
- A default answered after the decision is either refused at `--task decided`, pointing the
  person to `/sdlc-factory:decide` (or a restart), or accepted with the old decision kept as
  `decision-<n>.md`, as `restart` keeps one, and the run gated, reviewed and approved again. The
  spec chooses one and says why.
- A test reproduces #369: a READY decision, an open default answered, the builder resumed; the
  next `verdicts` never names `handback` with that build ungated and unreviewed.
- The build skill's `decide` step and the factory README say what happens to a default answered
  after the decision.
- `./check.sh` passes.
- **Moves O6:** the landing's "reviewed" means every line that lands was gated and reviewed.

## Affected

- **Area:** the factory's build loop.
- **Files & components:** `plugins/factory/scripts/factory.py` (`agent`'s task guard, `_task()`,
  `verdicts`, `restart_state()` if the void path is chosen), `plugins/factory/skills/build/SKILL.md`
  (its `decide` step), possibly `plugins/factory/skills/decide/SKILL.md`,
  `plugins/factory/README.md`, and `tests/test_factory.py` or its sibling.
- **Downstream:** every factory run whose decision leaves a default open, and the landing, which
  trusts that a READY build was reviewed.
- **Contracts:** only the current `decision.md` is ever a run's decision, and an escalated one sent
  back is kept as `decision-<n>.md`, never written over; `verdicts` decides from the rounds and the
  vouched records it already reads; a skill's WAIT is unchanged.

## Constraints

- Nothing the person answered is lost: a refused `decided` leaves the answer recorded where
  `/sdlc-factory:decide` reads it.
- A decision is never edited or overwritten; one made void is kept under its own name.
- The fix must hold under autopilot, which answers defaults itself.

## Open questions

- ~~Refuse `--task decided` once a decision is in, or void the decision and run the round again?~~
  Resolved: refuse (spec R1–R4, R8), with a `verdicts` stop behind it (R5); voiding is rejected
  under the spec's Alternatives.
- ~~Does the same gap exist for `direct` (a person's direction sent after the decision), and should
  the same rule cover it?~~ Resolved: no gap; `TASK_STEP` already refuses it, and R7 pins that.
