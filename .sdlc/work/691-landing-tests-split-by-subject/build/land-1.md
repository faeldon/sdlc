Both files are resolved, but the merged tree still has two failing tests. The cause is a file I'm not allowed to edit.

## What I did

Both conflicts were the same shape. 691 moved almost everything out of `tests/test_land.py` and `tests/test_train.py` into new files. The base side kept the old text of those sections, because 739's base already held 733's edits to them. I removed that whole base block in each file, so each now matches 691's version. 691's spec says the tests belong in files by subject, so that block's text is not kept.

733's edits to that old text had to go somewhere:

- **`tests/test_land.py`:** I appended 733's three additions at the end of the file: the `_round` helper, `test_a_stray_there_as_a_patch_round_opened_is_refused` and `test_a_file_an_earlier_patch_round_wrote_lands`, and `test_a_refused_amend_is_made_by_the_next_landing`. They're copied unchanged. The new files that now hold their neighbouring tests, `tests/test_land_base.py` and its siblings, are off limits to me, so the end of `tests/test_land.py` was the closest place I could edit. The file is now 2,079 lines, under the 2,600 limit. The imports it already had cover the new tests.
- **`tests/test_train.py`:** 733's only edit here was to `_patched`, and `_patched` is no longer in this file. It now lives in `tests/test_train_gate.py`, which I may not edit, so that edit is not carried over.

## What I couldn't keep

733's edit to `_patched` (the `review_build` / `record_review_build` lines in its sensitive-path review branch) still needs to go into `_patched` at `tests/test_train_gate.py:741`. Until then these two tests fail:

- `test_a_put_back_change_takes_its_patch_into_its_landing_commit`
- `test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]`

The same edit also belongs to any other copy of `_patched` in a file I couldn't touch. Someone with write access to `tests/test_train_gate.py` should apply it. The edit is the 7-line hunk to `_patched` in `git diff 75dc1e74 HEAD -- tests/test_train.py`.

I'd also move the three appended land tests into `tests/test_land_base.py`, next to the stray and amend tests they extend. That file is at 2,505 lines, so adding about 109 lines leaves it under 2,600.

## Evidence

- `ruff format --check` and `ruff check` on both files: clean.
- `grep` for conflict markers in both files: 0.
- `cmp` of each file against 691's version, run before I appended anything: identical.
- `pytest tests/test_land.py -k "stray_there or earlier_patch_round or refused_amend"`: 8 passed.
- `pytest tests/test_train.py tests/test_train_gate.py tests/test_train_patch.py`: 182 passed, 2 failed. The failures are the two named above, both from the unapplied `_patched` edit.
