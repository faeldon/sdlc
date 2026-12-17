# 422 — Plan

> How the change is built: the files it touches, the order of its slices, the test each slice
> owes, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/landing.py`
  - `_train_begin()`: build the train state before any far-behind move, not after.
  - `_bring_up_behind()`: takes the state and the main checkout; records each far-behind change's
    pre-move commit and the undo (`git -C <tree> reset --keep <from>`, `sdlc.py base`'s own undo
    for the move) as `moved` in its entry and writes the train state *before* the first move;
    after each move, records `fresh_branch()`'s own undo and state and writes again.
  - `_put_back()`: its target is `_back_to(mine)`: the pre-move commit when the change was moved
    from its own landing commit (`relanded`, a rebase), else `pre` as today. Reuses
    `_amend_record()`, the `reset --keep` and the `FIX_DOCS` checkout, only the commit changes.
  - `_train_stop()`: a moved change the stop can't put back before its move (no landing commit
    before the move, so its work would go with a reset) names the move's undo in its `put_back`.
  - A begin whose every change is left out removes the provisional state without logging a train.
- `plugins/factory/scripts/factory.py`
  - New `_landing_hashes(root, base)`: `_tree_hashes()` less `landing._unlanded()`'s paths, the
    one rule. Used by `cmd_snapshot()` (replacing its inline filter), the gate's before/after
    compare in `cmd_gate()`, and `accept_build()`'s digest.
- `plugins/factory/agents/arbiter.md`: the `checks.md` clause, in the code reviewer's words.
- Tests: `tests/test_land.py` (the train's undo record, the put-back, the accept digest),
  `tests/test_factory_gate.py` (the gate compare), `tests/test_skills.py` (the briefs' clause).

As built: `moved` is `{from, undo, state}`, `state` None until the move returns, then `fresh`'s
state or `refused`. A change with no landing commit before its move (the usual far-behind one,
fast-forwarded with its work uncommitted) can't go back before the move without its work going
with the reset, so its put-back stays at `pre`. `--stop` names the move's undo as `moved_undo`,
for the person, only while no landing commit holds the work (no `pre`, no `_landing_commit()`):
once one does, that reset would take the work off the branch, so nothing is offered (raised as a
default; round 1's KEPT). The recorded undo is `sdlc.py base`'s own,
`reset --keep`, which refuses where the base edited a file the uncommitted work edits too.

Not touched: `pre` keeps its meaning (the landing commit before the first stack), since `on`,
`_replay()` and `_train_waits()` read it as that.

## Work order

1. **Ignored output never moves a build.** Red: a gate writing only a base-ignored file passes;
   `accept_build()` is unchanged by a base-ignored file and changed by an unignored one. Green:
   `_landing_hashes()` and its three callers.
2. **The arbiter's `checks.md` clause.** Red: a test pinning the shared clause in the code
   reviewer's, approver's and arbiter's briefs. Green: the line in `arbiter.md`.
3. **The train's undo first.** Red: a begin killed between the move and the state write leaves
   the record (`moved.from`, `moved.undo`), and the recorded undo restores the original commit;
   a relanded far-behind change put back by `--stop` is at its pre-move commit. Green: the
   reorder in `_train_begin()`, `_bring_up_behind()`'s record, `_back_to()`.

## Tests

- `test_a_gate_leaves_out_what_the_base_ignores` (gate compare; outcome 2).
- `test_the_accept_digest_leaves_out_what_the_base_ignores` (accept digest; outcome 2).
- `test_the_arbiter_counts_a_checks_md_proof` (outcome 3).
- `test_a_begin_killed_after_a_move_leaves_its_undo` (outcome 1: crash record, undo restores).
- `test_a_put_back_returns_a_moved_change_to_before_its_move` (outcome 1: stop restores, and
  offers no undo of a move it undid).
- `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` (outcome 1: a moved change
  committed during the train is never offered a reset to before its work).

## Rollback

Nothing outside git: `git revert` undoes it. A train state written by this version carries a
`moved` key an older version ignores.
