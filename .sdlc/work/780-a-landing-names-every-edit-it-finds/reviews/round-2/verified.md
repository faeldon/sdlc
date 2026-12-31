- KEPT: security: C1: plugins/factory/scripts/landing.py:3797: `unmade_edits()` builds `made` from each round's live `_patch_diff()`, so a tracked file deleted after the round was reviewed counts as the round's own. `patch_unreviewed()` takes its paths from `_patch_item()`, which drops a path that is neither tracked nor on disk, so the deletion is never hashed either. No signal is raised, and the amend commits the unreviewed deletion. The fix is to count a deletion as the round's only when the vouched end snapshot already had the path gone, or to hash the deletion in `patch_unreviewed()`. It needs the test the change describes.

## Notes
- I read `unmade_edits()`, `patch_unreviewed()`, `_patch_item()` and `patch_round._patch_diff()` and traced the path by reading alone. I ran no tests.
- `_patch_diff()` compares the round's opening tree with the worktree as it is now, so a later `git rm` appears in it. That is why a deletion made after the round ends counts as the round's own.
- A modification made the same way is still caught: `patch_unreviewed()` hashes it against the snapshot.
