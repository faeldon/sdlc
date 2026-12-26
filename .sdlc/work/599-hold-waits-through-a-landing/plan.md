---
id: 599
slug: hold-waits-through-a-landing
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 599 — A hold keeps waiting while the change it waits on is being landed · plan

> The builder's plan, written after reading the code: the Approach touches more than a couple of
> files.

## Files to change

- `plugins/factory/scripts/holding.py`: `_change_trees()` lists every checkout
  (`factory._all_checkouts()`), not only those with a branch out (`factory.worktrees()`), and
  reads a detached one's branch with `factory.current_branch()`, which already gives the branch
  a rebase under way is rebasing (`rebase-merge/head-name` or `rebase-apply/head-name`). A new
  `_being_landed()` reads the train under way (`factory.read_train()`) and gives its members
  `run_records.member_state()` reads `live` or `proposed`. `dep_states()` reads such a member
  `waits` right after `closed`, whatever its worktree shows.
- `factory.worktrees()` stays as it is, a pinned copy of `sdlc.py`'s.
- `tests/test_holding.py`: the two tests below.
- `tests/test_train_lifecycle.py`: `_being_landed()` reads a change's state in the train, so
  `MEMBER_READERS` gets its cell for every state (`test_no_reader_of_either_state_is_left_out`).
- `tests/test_modules.py`: `HOLDING_NAMES` gets `_being_landed`.
- `plugins/factory/README.md`: the hold paragraph says a change being landed still holds its
  waiters.

## Work order

1. A dependency mid-rebase reads `waits`: test, then `_change_trees()`.
2. A train member with no branch out reads `waits`: test, then `_being_landed()` and
   `dep_states()`; the lifecycle and module registries; the README.

## Tests

- `test_a_dependency_mid_rebase_still_waits`: 288's worktree stopped on a rebase conflict, HEAD
  detached; `dep_states()` gives `waits`, `release_state()`'s `why` is only the still-waits line.
- `test_a_train_member_with_no_branch_out_still_waits`: 290 live in a train state, its worktree
  detached at its commit with no rebase; `dep_states()` gives `waits`, and once the member is
  ejected, `unknown`.
- `MEMBER_READERS["holding._being_landed"]`: its answer for each member state.

## Rollback

`git revert <sha>` undoes it all: the change writes nothing outside the repo and no state.
