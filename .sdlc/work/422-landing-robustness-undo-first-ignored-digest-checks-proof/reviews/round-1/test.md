VERDICT: PASS

## Notes

Each outcome in the intent has a test that would fail without it:

- **Undo recorded before the move:** `test_a_begin_killed_after_a_move_leaves_its_undo` interrupts after `fresh_branch` returns and before the second state write. It asserts `moved.from` and `moved.undo`, that `--stop` shows `moved_undo`, and that the reset restores the original commit with the work carried.
- **A stop returns a moved change to before its move:** `test_a_put_back_returns_a_moved_change_to_before_its_move` asserts HEAD is the landing commit from before the move. This is the relanded case. The other case follows open default D1.
- **Provisional state removed when every change is left out:** the existing `test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was` asserts `read_train(root) is None`. That would fail without the new unlink, now that the state is written before the move.
- **Gate compare ignores base-ignored output:** `test_a_gate_leaves_out_what_the_base_ignores` also asserts that an unignored file still fails the gate.
- **Acceptance digest ignores base-ignored output:** `test_the_accept_digest_leaves_out_what_the_base_ignores` also asserts that an unignored file still moves the digest.
- **Arbiter clause:** `test_the_arbiter_counts_a_checks_md_proof` pins the same clause in the code reviewer's, approver's and arbiter's briefs.

There is no `checks.md` in this change, so there were no checks to judge. The gate record is `GATE: PASS` (`./check.sh`, exit 0, tree unchanged); its 80-line tail doesn't include the pytest count.

I ran the following, with `6 passed in 7.21s` (a first attempt exited 75 for lack of a machine slot, and the retry ran):

`uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof`

- NIT: tests/test_land.py:4612: the outcome names "an ejection or stop", but only `--stop` is run on a moved, relanded change; `--eject` is covered only because it shares `_put_back()` {tests S low}
- NIT: tests/test_land.py:4635: the relanded stop never asserts that `put_back[0]` has no `moved_undo`, so an inverted `undone` check in `_train_stop()` would still pass this test {tests S med}
