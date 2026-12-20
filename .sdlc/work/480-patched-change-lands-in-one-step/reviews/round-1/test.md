VERDICT: PASS

Every requirement has a test or check that fails without the change.

## Notes

- **R1 and R2** are covered by `test_a_patch_round_done_before_the_first_landing_goes_into_its_commit`.
  - It asserts one new commit (`HEAD~1` equals the old head) and a clean worktree.
  - It asserts the round's edit and the `.amended` record are in the commit, and that the record is vouched.
  - It asserts one `Patched (patch-1): R1: say more` paragraph sits just before the `Sdlc-Landed:` trailer.
  - The second `land` leaves HEAD, the message and the ledger lines unchanged.
- **R3** is covered by `test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping`.
  - It asserts `train --run` ends `done`, "twice in a row" never appears, and `commit` is named once for the change.
  - It asserts `stack` follows, and that `patched.txt` and the paragraph reach the base branch.
  - The test builds a real patch round (gate plus verdicts) and moves the base under the change.
- **R4** is covered by `test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun`. It uses the `_hook` refusal.
  - After the refusal, HEAD hasn't moved, the record exists and has one ledger line.
  - After the rerun there is one commit, the paragraph appears once, and the record text and ledger line are unchanged.
- **R5** is covered by the existing `test_a_put_back_change_takes_its_patch_into_its_landing_commit`. The diff doesn't touch its assertions, and it passes.
- **R6** is covered by the `checks.md` section *Factory README names the first-commit patch*.
  - It joins the README's lines and squeezes spaces before grepping, so a rewrap can't break it.
  - It fails if the README sentence is reverted.
  - It is a single `sh` block that only reads, so it leaves the tree unchanged.
  - I did not run it.
  - The block greps a longer phrase than the spec's `grep -n "before its first landing"`, which is fine, and the README sentence satisfies it.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round`, exit 0, tree unchanged).
- **Tests I ran, in the foreground:** the four named above, `4 passed` in 15.88s.

- NIT: tests/test_land.py:1850: only the single-round case is tested; the spec's "several done rounds, oldest first" edge has no test {tests S low}
- NIT: tests/test_land.py:1850: no test for the plan-time refusal, where an unreadable ask record must refuse before `_set_impact()` writes anything {tests S low}
