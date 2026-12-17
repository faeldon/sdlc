VERDICT: PASS

## Notes

The kept change was made. `_train_stop` (`plugins/factory/scripts/landing.py`) now offers `moved_undo` only while the change has no `pre` and `_landing_commit(tree, name)` is `None`. `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` covers the reported path: it moves the change with its work uncommitted, lands it, stops, and asserts that no undo is offered and the work is still on the landing commit.

Both round-1 nits are still true:

- NIT: plugins/factory/scripts/landing.py:3351: the provisional state is readable while `--begin` is still moving branches, so a plain `train` reading from another session can return `commit` or `stack` for a change mid-move. Marking the state `beginning` until line 3363 and refusing to read it as a live train while begin runs would close that window {robustness S low}
- NIT: plugins/factory/scripts/landing.py:3403: a refused move is recorded as `state: refused`, but the change is marked `ejected` only after every move. A begin killed between the two resumes with the refused change live in the train {robustness S low}

Done well: the undo stays on offer in the one case that needs it (a begin killed with the work still uncommitted), and the relanded-change test now pins the opposite branch too.

Gate: `build/round-2.gate.md` records `./check.sh` passing with the tree unchanged (Build `38a445636ce09607`). I didn't run the gate.

Test run: `uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo` gave 3 passed.
