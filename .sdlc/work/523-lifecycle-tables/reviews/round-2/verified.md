- KEPT: docs: C1: plugins/factory/README.md:796-798: the new sentence says `fresh` refuses and names a landing train, but for a change offered a patch round it returns `held`, exit 0, before the train check is reached

## Notes

- **What the code shows:** in `cmd_fresh()` (`plugins/factory/scripts/factory.py`), the `patch_offer()` branch returns `state: held` before `train_refusal()` is called. A member at `stage: test` with a READY, or a shipped one not yet landed (`_unlanded_shipped()`), takes that branch and never hears of the train.
- **Branch safety:** the branch isn't moved on either path, so this is a docs defect, not a behaviour one.
- **Why the test misses it:** `test_fresh_never_moves_the_branch_of_a_change_live_in_a_train` asserts `refused` for a live member. I read it as using a change with no patch round on offer, though I didn't open its `_behind` helper.
- **For the builder:** `held` also comes back, before the train check, for a run upgraded to Tier 2 part way and for one at `stage: build`. The proposed "`held` where a patch round is on offer, and otherwise refused" leaves those two out. "`fresh` leaves its branch where it is, `held` or refused" covers every case.
- **What I ran:** reads, greps, `git status` and `git diff` of the README. I ran no tests and not the gate.
