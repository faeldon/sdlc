VERDICT: PASS

The round-1 change is made. `unmade_edits()` now builds `made` from each unamended round's whole diff, through `patch_round._patch_diff(root, ask["base"])[1]`, not from `_patch_item()`'s filtered paths. A round's `git rm` deletion therefore counts as its own edit, and a path that moved counts too.

`test_a_patch_round_s_own_deletion_is_no_unmade_edit` covers the deletion case. I ran it with `test_a_put_back_change_names_an_edit_no_patch_round_made`, and 3 tests passed. I didn't run the gate or the full suite, as instructed.

## Notes
- NIT: plugins/factory/scripts/landing.py:1266: `cat-file --filters` runs each path's smudge filter. Under Git LFS that can reach the network, or fail when the object is missing. A failure reads as `deleted`, so the path then shows as unreviewed. That is the safe direction, but the docstring could say a smudge failure reads as a change. {robustness S low}
- NIT: plugins/factory/scripts/train.py:1460: `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset, which costs one `git status` plus each unamended round's diff each time. The git-call bound test passes, so it is fine as it is. A memo would keep the reading cheap if trains grow. {cost S low}
- I dropped the README line-width nit. `awk 'length>100'` on `plugins/factory/README.md` printed two long lines (an existing "hold's answer" line and a diagram line). The one I raised in round 1 (line 283) wasn't among them.
- Done well: `unmade_edits()`'s docstring and inline comment say why the whole diff is read, and the new test pins the regression.
