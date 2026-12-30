VERDICT: PASS

Both tests the kept change asked for are in `tests/test_land_direct_train.py`, and they cover the two branches of `_direct_resume()` that had none. The 21 tests selected by `-k mark` passed, and I ran no others.

- **No record** (`test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh`, line 636): it kills the first direct close after the mark is written. The rerun then asserts the mark is cleared, one `close 001 --way direct --approved …` runs, the change is recorded landed, and `Close 001-aa` is on the remote's `main`.
- **Unreadable check** (`test_a_mark_whose_check_won_t_read_is_kept`, line 655): it makes `_close_check` return no JSON. It asserts exit 1, `way_on == "/sdlc:close 001"`, the unreadable text in the refusal, no close run, the remote's `main` unmoved, and the mark kept.

- NIT: plugins/factory/scripts/landing.py:4115: when close fails for a reason that has nothing to do with the remote (a dirty worktree, say) and close has no record, the stop message still says "Nothing landed: run `git pull --ff-only`". The pull is only the way on after a lost race. Wording it as "if close named a moved base, pull first" would be more accurate. {docs S low}

## Notes
- The two tests copy the shape of the existing fold-case tests, and they build `_marked` as a shared helper.
- I read the code and ran only the `-k mark` tests. I did not run the gate or the whole suite.
