VERDICT: PASS

## Notes

**The kept change was made.** It came from the test pass: R11's two untested branches in `_direct_resume()` (`landing.py:4130` and `:4134`). Both now have a test.
- **`test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh`** covers the no-record branch. It checks that the mark is cleared and that exactly one `close 001 --way direct --approved <key>` runs. The change is recorded as landed with no mark left, and its `Close` is on the remote. This branch matters for security because clearing the mark could have skipped the key. The test shows the step still goes through `--check`'s key, not around it.
- **`test_a_mark_whose_check_won_t_read_is_kept`** covers the unreadable branch. It patches `landing._close_check`, as the fold case does. It checks exit 1, `way_on == "/sdlc:close 001"`, that the refusal carries close's words, that no close runs, that the remote's base doesn't move, and that the mark is kept.
- **`_marked()`** leaves a change marked by stopping the direct close just before the real `close` runs, after `--check`. That is the state a real kill leaves. The builder's reason for this over editing the train's state by hand holds: a hand edit leaves the worktree dirty, so `--check` refuses on that instead of reaching the branch under test.

**What the rework touched.** Only `tests/test_land_direct_train.py`. Comparing `round-1.files` with `round-2.files` shows every other path's hash is the same, so `landing.py`, `train.py`, `closing.py` and `factory.py` are as round 1 passed them. The new tests add no subprocess, secret, network call or dependency. They monkeypatch only inside pytest's own fixtures.

**Still open from round 1.** These are Medium and PREEXISTING, not CHANGEs, and the rework didn't touch the code they're about:
- **Medium:** `way_refusal()` (`train.py:980`) doesn't refuse `--way direct` inside an agent's session (`AGENT_SESSION_ENV`). The fix is still one line, as `asking_refusal()` does it.
- **PREEXISTING:** `train --begin --by person` isn't refused in an agent's session either.

**What I checked and ran:**
- I read round 2's build note, its gate record (`Scope: round`, PASS, run remote), the round-1 file hashes against round 2's, the two new tests with their `_marked()` helper, and `_direct_resume()`.
- I ran `pytest tests/test_land_direct_train.py -q -n 1 -k "afresh or won_t_read"`: 2 passed.
