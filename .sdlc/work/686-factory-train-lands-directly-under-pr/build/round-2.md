I added the two missing tests for R11's other branches. No code changed in this round: the restored `landing.py` is as round 1 left it, so only `tests/test_land_direct_train.py` differs.

**The kept change (C1):** `_direct_resume()` had no test for "no record" or "unreadable". Both are now covered:

- **`test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh`**: close's `--check` shows no record for a marked change. The test checks that the mark is cleared and the step goes on as a first direct close. That means one `close 001 --way direct --approved <key>`, the change recorded landed with no mark left, and its `Close` on the remote.
- **`test_a_mark_whose_check_won_t_read_is_kept`**: `landing._close_check` is replaced with one that can't be read, as the fold case does. The test checks exit 1, the refusal carrying close's words, `way_on` set to `/sdlc:close 001`, no close run, the remote's base unmoved and the mark kept.

The reviewer suggested setting the mark by editing the train's state. My first draft did that, and it marked the change before the train's guards had run, while its worktree still held the records the guards amend in. `--check` then refused for the dirty tree, which is not the case under test. A real train writes the mark after the guards, so `_marked()` now marks the change by killing the direct close once the mark is written and before close runs, as a real kill would leave it.

**Proved it can fail:** I made the no-record branch never return and let an unreadable reading go on to close. Both tests went red on their assertions: the no-record case stopped with a refusal instead of closing, and the unreadable case ran a plain `close 001`. I put the lines back with Edit, and both passed again.

No decisions raised this round.

## Evidence

- `uv run --group dev pytest tests/test_land_direct_train.py -q -k "afresh or won_t_read"`: with the first draft's hand-edited mark, the no-record test failed on the dirty worktree. After moving to the kill, 2 passed. With both branches broken, 2 failed on their assertions. After restoring, 2 passed.
- `uv run --group dev pytest tests/test_land_direct_train.py -q`: 32 passed.
- `uv run --group dev ruff check tests/test_land_direct_train.py plugins` and `ruff format --check`: clean.
