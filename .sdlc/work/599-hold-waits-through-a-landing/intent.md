---
id: 599
slug: hold-waits-through-a-landing
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:52Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-29
depends_on:
serves: [O2, O3]
origin: self
fixes: [2026-12-26-29]
---

# 599 — A hold keeps waiting while the change it waits on is being landed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-26-29 (severity med): an approving hold voids itself while the change it waits on is
mid-landing. `dep_states()` in `plugins/factory/scripts/holding.py` reads a dependency as `waits`
only while `_change_trees()` finds its worktree, and `_change_trees()` reads `factory.worktrees()`,
which lists only checkouts with a branch out (`branch refs/heads/…` in `git worktree list
--porcelain`). A landing train stacks each change with `resolve <NNN> --onto`, a rebase, which leaves
the change's worktree on a detached HEAD until it finishes, and the change has no `Close` commit
yet. For that window the dependency reads `unknown`, "names no open or closed change".

`hold_wait()` then stops waiting (no id reads `waits`), and `release_state()` gives `starts: false`
with that reason. The build skill's hold side file runs `start` on every wait's exit, and
`cmd_start()` spends an approving hold whose release doesn't start and isn't only still waiting
(`spend_hold()`, 303 D5), so the person's yes is gone. On 2026-12-26, 596's "yes, draft the spec
once 581 land" was voided this way while the 581 → 592 train stacked 581: nothing ran, but the
person must answer 596's question again. Holds on 589, 591, 597 and 598 waited on 581 the same way.

- **Moves O2:** a yes the person gave to start a held change survives the landing it waits for.
- **Moves O3:** no second question for a hold whose wait simply ran through a train.

## Outcome

- A change whose worktree is mid-rebase (the train's `stack` or `resolve`, or a person's `sdlc.py
  resolve`) still reads `waits` in `dep_states()`, so `hold --wait` keeps waiting and no release is
  given while it lands.
- A change taken into a landing train under way, and neither landed nor ejected, reads `waits` in
  `dep_states()` whatever its worktree shows, until its `Close` commit is on the base branch.
- A test stacks a dependency the way a train does (a worktree detached mid-rebase) and shows
  `dep_states()` reads it `waits` and `release_state()` says only that it still waits; another shows
  a train member with no branch out reads `waits`. Both fail on today's code.
- `./check.sh` passes.

## Adds or removes

It adds one reading: where a worktree is mid-rebase, the branch it is rebasing (git's own
`rebase-merge/head-name` or `rebase-apply/head-name` in that worktree's git dir), and the train's
live members. Removing something underneath wouldn't do: `factory.worktrees()` is a copy of
`sdlc.py`'s, pinned to it by a test and read by every other caller for checkouts with a branch out,
so it stays as it is and `holding.py` reads the rebase state beside it. Treating every `unknown` as
still waiting would instead hide a typo'd or dropped id from the person forever.

## Affected

- **Area:** the factory's holds.
- **Files & components:** `plugins/factory/scripts/holding.py` (`_change_trees()`, `dep_states()`),
  maybe `plugins/factory/scripts/train.py` for a read of the train's live members; a test in
  `tests/test_hold.py` or the holding tests beside it.
- **Downstream:** `hold --wait`, `release_state()`, `start`'s `released` and the build skill's hold
  side file; `status` and the board, which show what a held change waits on.
- **Contracts:** `factory.worktrees()` stays a pinned copy of `sdlc.py`'s; holds stay read-only
  until the person's yes (303).

## Constraints

- A dependency that names no change at all, or one dropped, still reads `unknown` or `dropped`, as
  now: only a change being landed is kept waiting.
- No write: `dep_states()` and `hold --wait` stay read-only.

## Open questions

- Should `cmd_start()` also leave a hold unspent when its only other reason is a dependency that
  reads `unknown`, as a second guard? Recommended: no; with both readings fixed, `unknown` means the
  id names nothing, which is the person's to see.

## Approach

In `holding.py`, beside `_change_trees()`, read `git worktree list --porcelain` entries that are
`detached` and, for each, the branch named in its git dir's `rebase-merge/head-name` or
`rebase-apply/head-name` (`refs/heads/<branch>`); count such a worktree as that branch's, its stage
read from its `intent.md` as now. In `dep_states()`, before reading `unknown`, an id that names a
live member of the train under way (read through the train's state in the git common dir, as
`factory.py train` reads it: neither `landed` nor `ejected`) reads `waits`. Tests: one builds a
dependency worktree, starts a rebase that stops on a conflict so its HEAD is detached with
`rebase-merge/head-name` set, and asserts `dep_states()` gives `waits` and `release_state()`'s `why`
is only the still-waits line; one writes a train state naming the dependency as live with no
worktree branch out and asserts `waits`. The factory README's hold paragraph says a change being
landed still holds its waiters.
