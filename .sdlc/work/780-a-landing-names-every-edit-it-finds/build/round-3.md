I've addressed the security reviewer's kept change. A tracked file deleted after a done patch round ended now counts as an edit no round made. `land-check` names it, the batch isn't clear, and `land` refuses it. The full gate passed (remote gate run 52892187773).

- **security, [correctness], `landing.py` `unmade_edits()`:** fixed with the first approach the reviewer offered. A path in a round's diff that is gone from the worktree counts as the round's own only if the round's vouched end snapshot (`build/patch-<k>.snapshot`) also had it deleted. Where the snapshot doesn't name the path, it reads as it is where the change left the base branch. This sits in a new helper, `_gone_unmade()`. If the snapshot or git can't be read, `unmade_edits()` returns `None`, so the landing asks.

  The round's own `git rm` from round 2 still lands, because its snapshot has the file gone. A deletion after the round ends is refused, because the snapshot still had the file.

  With `git mv` after the round, the old path is named and refused. The new path is an addition made after the round. It is named as `changed since its last review`, the way any later edit is; that is the second follow-up already in `notes.md`. Either way the change can't land itself.

- **Git-call budget:** the first gate run of this rework went red on `test_a_green_train_of_three_gates_once` (261 git calls in the train's readings, against a bound of 255). `unmade_edits()` was looking up the base branch and the fork on every reading. Only `_gone_unmade()` looks them up now, when some path is actually gone, and the test passes.

**Test:** `test_a_deletion_after_a_reviewed_round_is_named_and_refused`, run for both `rm` and `mv`. A reviewed patch round edits README.md, and afterwards a tracked file outside the folder is deleted with `git rm`, or moved away with `git mv`. `land-check` names it and the batch isn't clear. For `mv` the new path is also named as changed since review. `land` refuses with the deleted path's name, and HEAD doesn't move.

**Broken run:** with `_gone_unmade()` made to return an empty set, both cases failed on `assert (… guard.txt: remove each before the yes) in […]`. I restored it with Edit, and `git diff` shows no break left in the code.

## Evidence

- `uv run --group dev pytest -q tests/test_land_base.py::test_a_deletion_after_a_reviewed_round_is_named_and_refused` before the fix: 2 failed, the signal missing for both `rm` and `mv`.
- After the fix, `pytest -q -n 2 tests/test_land_base.py -k "deletion or no_round_made or no_patch_round_made or outside_its_folder or line_endings or unreviewed_patch"`: 13 passed.
- First `factory.py check 780`: remote gate run 52891213463 red on `test_a_green_train_of_three_gates_once` (261 git calls).
- After the lazy lookup, `pytest -q -n 2 tests/test_train_gate.py::test_a_green_train_of_three_gates_once tests/test_land_base.py -k "…"`: 9 passed.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: every file already formatted.
- Second `factory.py check 780`: remote gate run 52892187773 passed, and plugin validation passed.
- `git status --short`: only this change's files are changed, and nothing is staged.
