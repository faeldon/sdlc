- KEPT: code: C1: plugins/factory/scripts/landing.py:3960: `--stop` offers `moved_undo` (`reset --keep <pre-move commit>`) even after `land` committed the moved change's work during the train, so running it takes the landing commit and its files off the branch and out of the tree; offer it only while the change has no landing commit, and test the committed-then-stopped case

## Notes

- I settled this by reading the code and ran no test. I read `_train_stop()`, `_back_to()`, `_put_back()`, `_bring_up_behind()` and `fresh_branch()`, the diff of `landing.py`, the intent, plan, decisions and the round 1 gate record (PASS).
- For a change that was moved with its work uncommitted, `relanded` is false. `_back_to()` therefore returns `pre`, which is never equal to `moved.from`, so the guard at lines 3958-3961 sets `moved_undo` whether or not `land` has committed since the move. Once it has, the tree is clean, so `reset --keep <from>` would succeed and drop the only commit on the branch that holds the work (it would remain only in the reflog).
- The only assertion on `moved_undo` is `tests/test_land.py:4607`, in the uncommitted, killed-begin case. `test_a_put_back_returns_a_moved_change_to_before_its_move` covers the relanded case and never checks for the key.
- D1's open default says `--stop` shows the move's undo. Its stated reason is that a reset back would take the landing commit's work out of the tree, and the command now offered does exactly that. The rework should keep D1's wording consistent with the narrowed offer.
