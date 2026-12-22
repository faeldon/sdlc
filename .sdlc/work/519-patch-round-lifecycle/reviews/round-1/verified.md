- KEPT: security: C1: plugins/factory/scripts/landing.py:1147: `patch_unreviewed()` drops paths `_unlanded()` says can never land, but `_amend_patch()` stages `_patch_item()`'s paths unfiltered. A file an unreviewed patch round adds, ignored by the base but not by the branch, is left out of the signal and still committed, even under `land --by auto`. Make the signal, the `.amended` record and the staging use one filtered list, and have the test assert the file is not in `HEAD`.

## Notes

- **Code read:** `patch_unreviewed()`, `_unlanded()`, `_base_ignored()`, `_patch_item()`, `_amend_patch()`, `_stage()`, `_patch_diff()` and `test_a_put_back_changes_unreviewed_patch_is_a_signal`, plus the `landing.py` diff and the round gate record (PASS).
- **What confirms it:** `_stage()` is a plain `git add -- <paths>`, so only the branch's own ignore rules apply. A path the round's worktree tree shows is one those rules don't ignore, so it gets staged. The test unlinks `out/gate.log` just before `land`, so it never checks this.
- **Not run:** I didn't reproduce it and ran no tests, since reading the code settled it. The reviewer reports its own reproduction.
- **The fix:** filter in `_patch_item()`, as the reviewer suggests. This matches `_base_ignored()`'s docstring ("neither counted nor staged") and keeps R5's "less what can never land" true. `_patch_plan()` also reads `_patch_item()`, so the first landing commit gets the same filter. The builder should check that path too.
- **The fallback:** the reviewer's other option, not subtracting `_unlanded()` in `patch_unreviewed()`, would still commit gate output the base ignores, and would depart from the spec's design. I'd take the filter.
