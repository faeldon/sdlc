I fixed the one kept change. A patch round that deletes a file with `git rm` (or moves one with `git mv`) no longer has that deletion called an edit no round made. The full gate passed again.

- **code, [correctness], `landing.py` `unmade_edits()`:** fixed as the reviewer asked. The list of what a round made now comes from the round's whole diff from its opening tree (`patch_round._patch_diff(root, ask["base"])`), not from `_patch_item()`'s staged paths. That diff includes deletions and a move's old path. A round whose ask record or diff won't read still gives `None`, so the landing asks. I updated the docstring to say this.

**Test:** `test_a_patch_round_s_own_deletion_is_no_unmade_edit`. A put-back change's done patch round runs `git rm` on a tracked file outside the change's folder, and `unmade_edits()` is then `[]`. `land` then commits, and the landing commit no longer holds the file. I didn't add a separate `git mv` test: the same diff lists both the old and new paths.

**Broken run:** on the old code the test failed on its first assertion, `['old.txt'] == []`, and it passes with the fix. That run of the old code serves as this requirement's proof that the test can fail.

## Evidence

- `uv run --group dev pytest -q tests/test_land_base.py::test_a_patch_round_s_own_deletion_is_no_unmade_edit` before the fix: 1 failed, `assert ['old.txt'] == []`.
- After the fix, `pytest -q -n 2 tests/test_land_base.py -k "deletion_is_no_unmade or no_round_made or no_patch_round_made or outside_its_folder"`: 7 passed.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: every file already formatted.
- `factory.py check 780`: remote gate run 52889559751 passed, and plugin validation passed.
- `git status --short`: only this change's files are changed, and nothing is staged.
