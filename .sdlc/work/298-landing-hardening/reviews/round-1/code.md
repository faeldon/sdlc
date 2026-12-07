VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:204: `_note_unrecorded()` reads the existing `runs/unrecorded` without checking that the ledger vouches for it, then vouches the rewrite, so a tampered note becomes a trusted one. I reproduced it: note a failed write for `round-1`, truncate the note by hand (`unrecorded()` stops), then record a run of `round-2`. The note is now vouched and `unrecorded(round-1)` returns None, so `round-1` is judged on its older record. This breaks R4 ("a note with a line deleted is never read as no failed write"), and it also happens right after `session_edits()` flags a builder's edit, because `_record_evidence()` runs next. The fix: when the note exists and `factory.vouched()` is False, write the new text without vouching it, unless the old note had at least one line and every line was this reply's own. That exception keeps `test_a_failed_record_files_the_reply_and_is_named` passing (a failed vouch, cleared by that reply's next recorded run). Add a test that tampers with the note, records another reply's run, and asserts the stop remains.

## Notes

- NIT: [correctness] tests/test_land.py:3887: no test covers R3's "a list that can't be vouched is never written". Make `factory._vouch` raise `OSError` during `land-fix --ask`, then assert that `--ask` succeeds and `build/land-1.untracked` is absent. {tests S med}

**Done well**
- The wrapped `- RECOVER:` line goes through the existing `unwrapped()`, not a second regex, and an unread line is still quoted as the approver wrote it.
- The replay checks every path for symlinks before writing any, so it stays all or nothing. Its test covers a symlink in the worktree, a symlink mode and an old state with no modes.

**Deviation checked:** an unvouched note that holds the reply's own line shows that line's reason rather than R4's "isn't a record the script wrote". It is still a stop, and the existing test needs it, so I raise nothing on it.

**What I ran**
- `git status` and `git diff`, and read the gate record (`./check.sh`, PASS).
- One throwaway script in a temp directory, against a scratch git repo, to reproduce the finding above.
- I did not run the gate or any of the repo's tests.
