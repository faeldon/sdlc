I fixed the bug the code reviewer kept and added the nit's assertion. All the tests I ran pass, and lint is clean. Nothing is committed.

Last round, the lint check only ran as part of a longer command, so the script couldn't see its result. I've now run it on its own.

The bug: `train --stop` could offer an undo command that deletes a change's work. It no longer does once that work is committed.

## Rework, round 1
- **KEPT (code), `landing.py:3960`:** `--stop` now shows the move's undo as `moved_undo` only while no landing commit holds the work, meaning the change has no `pre` and its branch tip isn't its landing commit. Before this fix, it also showed it after `land` had committed the change during the train. Running that `reset --keep` to the commit from before the move would have taken the landing commit and its work off the branch.
  - The new test `test_a_stop_offers_no_undo_that_would_drop_a_landed_commit` moves a far-behind change with its work uncommitted, lands it, then stops the train. It checks that no `moved_undo` is offered and that the tip is still the landing commit with the work in it.
  - Before the fix the test failed for the reported reason: `moved_undo` was present.
  - I first wrote the last check as "the tip's hash is unchanged", which was wrong: the stop amends its records into the landing commit, so the hash changes. It now checks that the tip is a landing commit and still holds the work.
- **Nit (test), `test_land.py:4635`:** the relanded-change stop test now asserts there is no `moved_undo` in `put_back[0]`, so flipping the `undone` check would fail it.

The killed-begin test still sees `moved_undo` when nothing has been committed, which is the one case that should show it.

## Tests run
- The three tests for the train's undo: 3 passed.
- The landing selection (`-k "behind or stop or eject or put_back or accept or begin or ignore or digest"`): 41 passed.
- The train selection (`-k "stop or eject or begin or put_back"`): 56 passed.
- `ruff check` and `ruff format --check` on the two changed files: clean.

## plan.md
The "As built" paragraph now gives the rule for when `moved_undo` is offered, and the Tests list names the new test and the relanded test's new assertion. Nothing was added to `notes.md`.

No new decisions this round; the round-1 default about where a moved change is put back still stands.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo
$ uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"
$ uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back"
```
