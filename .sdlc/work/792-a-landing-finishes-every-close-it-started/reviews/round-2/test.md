VERDICT: PASS

The kept change from last round was made, and the R1 test for a base branch moved back by hand is a real test.

- **The `@needs_uv` move:** `_landed_unfinished` at `tests/test_train.py:1392` has no decorator now, and the 456 R21 test has `@needs_uv` again at line 1520, directly above its `@pytest.mark.parametrize`. The three new tests named last round carry it too: `test_a_landed_change_with_its_worktree_standing_is_finished_first` (1404), `test_a_finish_asked_for_another_deploy_stops_before_close` (1469) and `test_stop_leaves_a_landed_unfinished_change_and_names_it` (1501).
- **R1's lost-`Close` case:** `test_a_landed_change_whose_close_the_base_lost_is_refused_never_closed_again` (line 1428) does `git reset --keep` to the commit before the member's `Close`. It then asserts four things:
  - The train reading stops naming the change and the lost commit.
  - `land --close` refuses with the same words.
  - A spy on `factory._sdlc` sees no `close` call.
  - `main`, the train's record and the worktree are unchanged.

  It would fail if either `_unfinished()` or `_finish_landed()` ran `close` again.
- **The gate:** `build/round-2.gate.md` shows `Verdict: PASS` for `./check.sh --round --remote`, scope `round`, exit 0. I did not run any tests myself.

## Notes
- I did not map R2–R15 to their tests this round; I checked only the kept change and R1. The gate passed on the full reworked set.
