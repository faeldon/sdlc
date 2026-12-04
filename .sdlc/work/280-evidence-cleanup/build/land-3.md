FIX: MADE

264's landing reask and mend tests in `tests/test_land.py` now hold without the old-rules fallback. All 8 pass, and `ruff check` and `ruff format --check` are clean on the file. Only `tests/test_land.py` changed, and I ran no git command.

**What failed:** only `test_a_landing_round_reasks_once_then_stops`. After the reask the round should stop, but it came back `pass`. The reask's stand-in session wrote a record saying it had run the command its `NO_EXIT` reply cites, exiting 0. That record made the reply pass. Under the old rules, the missing `exit:` line had kept the reply unread.

**The fix:**
- `_replies()` takes an optional `ran` argument: the text whose `$ ` lines are what the session ran (`said_calls()`). When it's not given, it defaults to the reply's own citations, so the other callers behave as before.
- The reask test now passes `ran=""`. So the reask session runs nothing its reply cites, its record says so, and the reply stays unread. A comment there gives the reason.

The other 264 tests, `test_a_landing_mend_is_once_a_role_a_round` and the mend tests beside it, already passed. Their replies are given vouched records by `_recorded()` and by `_replies()`.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "reask or mend"
$ uv run --group dev ruff check tests/test_land.py
$ uv run --group dev ruff format --check tests/test_land.py
