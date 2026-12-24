VERDICT: PASS

- PREEXISTING: scripts/closing.py:4334: the release question names the leftover commit it replaces only when there is no release record, so a proposal stopped after its record and before its push, then asked again on another plan, replaces that commit without saying so. The builder's `notes.md` records it too. I read this in the code and did not run it.

## Notes

**Outcomes and the tests that cover them** (Tier 1, so the intent's Outcome stands in for requirements):
- **A stopped proposal still replaces the leftover:** `test_a_proposal_stopped_over_a_leftover_still_replaces_it` stops before and after both the record and the ref's move. Under the old order, the `record`, `before=True` case would leave no record and a ref on the new commit, so the rerun would refuse.
- **A rerun finishes without a second commit or pull request:** the same test asserts that `commit` is not redone once recorded, that one pull request is open, that there is one `Release 0.5.1` commit, and that the ref and branch match. `test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun` covers git refusing the ref update, using a real lock file.
- **A commit release never pushed is still refused:** `test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused` covers all four stop points. It asserts the command is given, the other person's commit is untouched and no pull request is opened.

**The tests can fail:** each stand-in raises `Stopped` under `pytest.raises`, so one that never fired would fail the test. The builder reports breaking the code for each outcome and seeing the tests go red. I didn't repeat that, since I don't edit files.

**Test file:** the tests are in `tests/test_release_pull_request.py`, not the `tests/test_pull_request.py` the intent names. That is the right file, since 543's leftover tests are there.

**Checks:** the change has no `checks.md`, so there are none to judge.

**Gate:** `build/round-1.gate.md` shows `GATE: PASS`. Attempt 1 failed on `test_no_test_takes_a_fixture_it_never_uses`, with `1 failed, 8176 passed, 108 skipped`. Attempt 2 exited 0, but the kept tail of its output shows no test count.

**My run:** `uv run --group dev pytest tests/test_release_pull_request.py -q -n 1 -k "over_a_leftover or stopped_over or ref_that or ref_keeps or stopped_anywhere"` gave `30 passed`. My first shell command didn't run because the machine's slots were short, and later commands ran normally.
