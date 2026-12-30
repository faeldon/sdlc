---
id: 683
slug: train-begin-syncs-the-base
tier: 2
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T01:43Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-7
depends_on:
serves: [O3]
origin: self
---

# 683 — A train's begin syncs the base instead of asking for a hand pull

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Under `[git] land = "pr"`, `factory.py train --begin` asks `sdlc.py pr-check` first
(`landing.pr_refusals()`, called at the top of `train._train_begin()`). When the local base branch
is behind the remote's, `pr-check`'s `base branch` line (`closing._base_line()`) is unmet, and the
train refuses with `<base> is behind <remote>'s: run git pull --ff-only on it`. The person has to
leave the landing, pull by hand and ask again, and an autopilot run stops there with nobody to
pull.

Since 681, `new --worktree`, `base` and `resolve`'s start already pull the base themselves, through
`closing.pull_base()`: forward only, only to what the remote holds, from a clean main checkout. A
train's begin is the one early step that still asks for the same pull by hand. It gets a pull only
by accident, when a far-behind change's bring-up runs `base` (`_bring_up_behind()`), which is after
the refusal. The factory never runs a network git call itself, and core has no command that only
pulls the base, so the train has nothing to call.

## Outcome

- `sdlc.py` has a command of its own that pulls the base through `closing.pull_base()` and prints
  its report (`state` `current`, `pulled`, `ahead` or `left`, with `why` and the hand command),
  and nothing else. It is not `sync`, which mirrors a change to its issue.
- `factory.py train --begin` runs it before `pr_refusals()` and before it records the train's tip,
  so a base that is only behind is pulled and the train begins on the pulled tip, with no refusal
  and no counted move. Its JSON carries the pull's report, and `/sdlc-factory:land` relays the
  line as it does `open-seed`'s.
- A base the pull leaves alone (ahead, diverged, unreadable remote, a dirty main checkout, or in
  this repo a range touching running code) is refused as today, by `pr-check`, with the pull's
  `why` and hand command beside it.
- An autopilot run whose base is only behind begins its train instead of stopping.
- Tests show each case without reaching the network.

- **Moves O3:** one fewer hand step, and one fewer autopilot stop, between a landing's yes and its
  train.

## Adds or removes

It adds one core command and one call to it, and removes a hand step: the `git pull --ff-only`
refusal no longer fires for a base that is only behind. It adds no new pull logic; the rule for
when the base may move stays `pull_base()`'s alone. Removing the `base branch` check from
`pr-check` instead wouldn't do: a base that is ahead or diverged must still refuse.

## Affected

- **Area:** the factory's landing train, and core's base pull.
- **Files & components:** `scripts/sdlc.py` (the new command, `READ_ONLY` and `ALLOW_RULES` left
  without it), `scripts/closing.py` (`pull_base()` reused, `_base_line()`'s wording),
  `plugins/factory/scripts/train.py` (`_train_begin()`), `plugins/factory/scripts/landing.py`
  (`pr_refusals()`), `plugins/factory/skills/land/SKILL.md` and `pr.md`, `docs/REFERENCE.md`,
  `plugins/factory/README.md`, `AGENTS.md`, tests.
- **Downstream:** everyone landing through the factory under `land = "pr"`, and autopilot runs.
- **Contracts:** the writes before a WAIT (the pull is 681's named exception, here made after the
  landing's yes); `READ_ONLY` and `ALLOW_RULES`; the factory runs no network git call and reaches
  core only through `factory._sdlc()`; `sensitive` paths `closing.py` and `train.py`; the scripts
  run on Windows; no git call names `main`.

## Constraints

- The pull is `pull_base()`'s, unchanged: forward only, never a stash, merge, rebase or reset, and
  never a refusal of its own.
- The new command writes, so it is in neither `READ_ONLY` nor `ALLOW_RULES`.
- A train begins on the tip it read after the pull; a pull at begin is never a counted move.
- Tests never reach a real remote.

## Open questions

- ~~The command's name (`pull`, `pull-base`, or another)?~~ Resolved: `pull-base` (spec R1).
- ~~Does the sync also run where the base lands locally, where `pr_refusals()` asks nothing?~~
  Resolved: no, only under `land = "pr"` (spec R5); the local case is seed `2026-12-30-5`'s.
- ~~While a train is live, should anything but begin call the sync?~~ Resolved: begin only, and
  never while a train is under way (spec R4).
- ~~Does `open-seed` and autopilot's own begin need the same call, or do they already get it
  through `new --worktree`?~~ Resolved: `open-seed` and autopilot's intents already pull through
  `new --worktree`; autopilot's own start still refuses on a base only behind, left as it is.
