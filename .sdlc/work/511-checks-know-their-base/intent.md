---
id: 511
slug: checks-know-their-base
tier: 2
impact: minor
stage: shipped
created: 2026-12-21
opened: 2026-12-21T12:23Z
updated: 2026-12-21
shipped: 2026-12-21
idea: 2026-12-20-23
depends_on:
serves: [O3]
origin: host
---

# 511 — Acceptance checks compare against the change's own base, even when stacked in a train

## Problem

A change's `checks.md` often holds a check that compares the change with where it began: "the
invariants section is unchanged", "only docstrings change in the scripts", "every command the old
skill ran is still said". Builders write that base as `git merge-base HEAD main`, and nothing tells
them otherwise: `plugins/factory/agents/builder.md`, where the builder learns to write `checks.md`,
says only that a check exits 0 while the outcome holds and leaves the tree unchanged.

That base is right in the change's worktree and wrong once a landing train stacks the change on
another that hasn't landed (`resolve --onto`, `plugins/factory/scripts/train.py`). The merge base
with `main` is then below the change underneath, so the comparison takes in that change's diff
too, and a check that passed at the build fails as stacked, where the train runs the checks again
(`accept`). In another repo this cost a patch round. This repo's own changes write the same base:
507's `checks.md` uses `git merge-base HEAD main` three times and 508's several more, each safe only
while its change lands alone or first in its train.

## Outcome

- A check can name the change's own starting point by one stable means, the same in the change's
  worktree, at the build's `precheck`, at the landing's `accept` before the stack and as stacked:
  the commit the change's own work sits on, which is the base branch's merge base for a change
  alone and the stacked commit below it in a train.
- The builder's guidance on `checks.md` says to compare against that, never `git merge-base`, with
  one example.
- A check whose command still names `merge-base` is flagged where the person and the approver see
  it, without refusing a host's existing checks.
- A test runs a check that compares against the change's base, stacked on another change in a
  train fixture, and it passes; the same check written with `git merge-base HEAD main` fails there.
- `./check.sh` passes.

## Adds or removes

It adds one value checks are given and one warning. Removing something instead was weighed: the
train could run the checks only before stacking, but the stacked rerun is what catches a change
that breaks once it sits on another, so it stays. Guidance alone was weighed too: a builder told
to use "the stacked commit's parent" still has no command that finds it in every place a check
runs, so the value has to come from the script that runs the check.

## Affected

- **Area:** acceptance checks: how `sdlc.py accept` (and the factory's `precheck`, `accept` and
  the train's stacked rerun) run a check, and how the builder writes one.
- **Files & components:** `scripts/sdlc.py` (`cmd_accept()`, `acceptance()`), the factory's
  `landing.py` and `train.py` where they run `accept`, `plugins/factory/agents/builder.md`,
  `docs/REFERENCE.md`'s acceptance checks section, tests.
- **Downstream:** every host's `checks.md`, written by a builder or a person; ship's `accept` for a
  change built by hand; the landing's question, which shows each check's command.
- **Contracts:** the host-facing `checks.md` contract in `docs/REFERENCE.md` (a check is one `sh`
  block that exits 0 while the outcome holds); the scripts run on Windows (any new value reaches a
  check through its environment, never a shell-only construct).

## Constraints

- A host's existing `checks.md` keeps running exactly as it does today: nothing new refuses it.
- The value is the script's, never a check's own guess, and is right before the stack and as
  stacked.
- No check runs in a new place or under a new prompt: the read-only list and the landing's
  prompts are unchanged.

## Open questions

- ~~What the value is and how a check reaches it?~~ Resolved: the environment variable
  `SDLC_BASE`, set by `sdlc.py accept` for every check (spec R1, R2).
- ~~Where the train knows a change's stacked base, and what a change built by hand gets?~~
  Resolved: the train's `on`, passed as `accept --base` (R3, R4); by hand, the merge base.
- ~~Where the `merge-base` warning shows?~~ Resolved: `acceptance()`'s `warnings`, carried to
  `checks`, `preflight`, `accept`, ship's Step 1, the landing's details and signal, and the
  approve prompt; never `vet` (R6–R8, R11).
- ~~Whether the old 507 and 508 `checks.md` files need anything?~~ Resolved: no; they are warned
  when listed and stay correct landing alone or first.
