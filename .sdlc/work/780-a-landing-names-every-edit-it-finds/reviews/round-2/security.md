VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:3797: The rework now reads `made` from each round's live diff, `_patch_diff(root, ask["base"])`, which compares the round's opening tree with the worktree as it is now. That clears the round's own `git rm`, as last round asked. But it also counts any tracked file deleted after the round ended as the round's own. The signal doesn't catch it either: `patch_unreviewed()` still takes `_patch_item()`'s filtered paths, which leave out a path that is neither in the index nor on disk, so a deletion is never hashed against the round's snapshot. So a staged deletion nobody reviewed gets through the change's own control. Someone runs `git rm` on a test, a guard or a CI file in a put-back change's worktree after its patch round is reviewed. `unmade_edits()` returns `[]`, `patch_unreviewed()` returns `[]`, no signal is raised, and with `land.auto` or autopilot the batch counts as clear and lands itself. The amend commits the deletion. Round 1's code named and refused this. A modification made the same way is still caught as `changed since its last review`, so only deletions get through. That breaks the intent's Outcome ("No staged edit reaches a landing commit through a patch round that didn't make it… Such a batch is never clear"). Fix: count a deleted path as the round's only when the round's vouched end snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()` at `_record_patch_end`) already had it gone. Or put the round's deletions into the set `patch_unreviewed()` hashes, with the snapshot recording a deleted path as `deleted`, so a reviewed deletion clears and a later one is named. Add a test: a done, reviewed patch round edits README.md; afterwards `git rm` deletes a tracked file outside the folder. The landing should then name the deleted path and refuse to land it.

## Notes

**Trust boundary.** The only boundary here is the put-back change's worktree. A person or another process can stage edits there, and the landing's amend commits whatever is staged. The rework moves where `made` comes from, so I reviewed that move, the kept change, and the new test.

**Kept change: done.** `unmade_edits()` now builds `made` from `factory.patch_round._patch_diff(root, ask["base"])[1]`. A round's own `git rm` (and a move's old path) is no longer called unmade. `test_a_patch_round_s_own_deletion_is_no_unmade_edit` covers this. It fails closed: a missing ask record or an unreadable diff gives `None`, which becomes a refusal and a signal.

**What I ran.** I ran read-only probes from a temp folder (since removed), using the test file's own helpers and the conftest:
- A round edits README.md and ends `done`. Afterwards a hand `git rm old.txt` runs. Result: `unmade_edits` gave `[]`, `patch_unreviewed` gave `[]`, `cmd_land` committed, and `old.txt` was gone from HEAD.
- The same run with a hand modification of `old.txt` instead: `patch_unreviewed` gave `['old.txt']`, so the signal stands.
- When a round deletes a file itself, its end snapshot leaves the file out. So the snapshot can tell a deletion the round made from one made after it ended. That is what the first fix above relies on.

**Other notes.**
- Info: D4 (an edit made after a round opened counts as that round's) already covered modifications, and the signal catches those. The CHANGE above is the deletion case, which D4's "named as changed since its last review" doesn't hold for.
- Info: the gate record for round 2 is PASS (`./check.sh --round --remote`, scope round).
- The rest of the diff is unchanged from round 1, which passed, and I didn't raise it again.
