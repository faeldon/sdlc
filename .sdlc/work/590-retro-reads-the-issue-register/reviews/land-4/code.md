VERDICT: PASS

No findings. The conflict resolution in `tests/conftest.py` and `tests/test_archive.py` holds up. Earlier rounds passed the rest of the diff, and I didn't reopen it.

## Notes
- The earlier `once()` TypeError reported in `land-3.md` is gone. This diff doesn't touch `once()` in `register_github.py`. It adds only `history()`, `history_of()`, `retired_ever()` and their helpers.
- The `conftest.py` merge keeps both the `FAKE_GH_LAG` handling from 587 and the `--state` filter from 590. The fixture now clears both `FAKE_GH_LAG` and `FAKE_GH_PAGE`.
- The `land-4` gate record is a `Scope: bisect` attempt, so it's not a landing gate. I read the 590 diff against the spec and ran the tests named below.
- Tests I ran, in the foreground with `-n 2`: `tests/test_archive.py`, `tests/test_register_github.py` and `tests/test_bugs.py`. All 394 passed. That includes `test_sync_and_close_keep_the_filed_text`, which `land-3` couldn't get past.
- I didn't run `tests/test_retro.py` myself. `land-3` saw it pass, and `land-accept` records `ACCEPT: PASS`.
- Done well: `history_of()` is pure and keeps no login. It counts only marks from a member, a marker on the first line, and a reason the entry's kind allows. `register_history()` parses `gh api --paginate` pages as JSON arrays one after another, so no `gh` version matters.
