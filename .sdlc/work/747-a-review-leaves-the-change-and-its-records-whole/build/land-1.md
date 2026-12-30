I resolved the conflict by taking the split `tests/test_land.py` from the train and moving 747's three test edits into `tests/test_land_base.py`. The three edited tests pass.

**`tests/test_land.py`:** An earlier change in the train (691, commit 94be1645) split this file by subject. It went from about 9,480 lines to 2,079, and the conflict was git trying to line up those two shapes. I took the train's version whole. It already carries 752's edits to `_round` and `test_a_file_an_earlier_patch_round_wrote_lands`. 747's own diff to this file touched only three tests, and the split had moved all three out, so the file needs nothing of 747's. No conflict markers remain.

**`tests/test_land_base.py`:** This is where those three tests now live. It is not on the prompt's list, but the split commit changed it, so I edited it and left the other files alone. I reapplied 747's three edits as written. Each one makes the expected `land-mend` or `land-reask` prompt end with the `common`/`before` part:
- `test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped`
- `test_a_landing_bare_changes_is_mended_never_arbitrated`
- `test_a_landing_unrun_pass_is_mended_not_counted`

I couldn't keep nothing, and I noticed nothing else to flag.

## Evidence

- `grep -c '^<<<<<<<'` on `tests/test_land.py` and `tests/test_land_base.py` gave 0 for both.
- `uv run --quiet --group dev pytest -q tests/test_land_base.py -k "no_verdict or bare_changes or unrun_pass"`: 3 passed, 77 deselected.
- I did not run the full suite.
