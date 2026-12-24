VERDICT: PASS

## Notes

No Critical or Required findings, and no nits.

**Against the intent**
- **First outcome:** the new `_unmerged` case commits from inside the `_unmerged()` call that `_step_unrecorded()` makes. It asserts exit 1, `delete branch failed`, and that the branch still holds the commit.
- **Second outcome:** the builder's evidence (Run 1, Call 7) shows this case going red (`assert (0 == 1)`) with the `c.verified` read moved below `_unmerged()`, while the two older cases still passed. Call 11 shows `scripts/closing.py` back to `HEAD`. I did not repeat that mutation, since I write nothing.
- **Constraints:** `git diff --stat HEAD -- scripts` is empty, and the test stays unmarked.

**The departure from the Approach (D1) is sound.** The commit is made after the real `_unmerged()` has read the branch. A commit made before it would be refused at `verify` (`scripts/closing.py`, `_step_unrecorded()`), so close would never reach the branch's move and the test couldn't pin the order of the read.

**Done well:** `during` patches `_unmerged` only while `_step_unrecorded` runs, so the earlier `_unmerged()` call in `_finish()` isn't affected, and the comment says why. The change also reuses the existing parametrized test instead of adding a near-copy.

**Ran:** `uv run --group dev pytest -q tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost` gave 3 passed. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, round scope).
