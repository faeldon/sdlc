VERDICT: PASS

The leak scan now reads what the landing pushes, and the other two nits need no code change. The gate passed on the landing round.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The Approach names no command to run. The closest path is the scan's own tests, which I ran.
- I ran `scripts/sdlc.py`'s `issue_drop()` trusted-comment test only through the builder's account: it says `issue_drop()` already filters on `TRUSTED` and its test already covers that. I didn't rerun that test.
- Nit 3 (`there()` in `_post_once()`) was kept, because `test_a_stopped_verdict_posts_once` reaches it. The change's title still says "an unreachable skip goes", which is now wrong.
- The builder's report also raises a real gap: `there()` matches any earlier verdict or notes, not the one being posted. A stopped re-triage on an issue that already has a verdict could lose the new verdict. It sits outside the named function and is already in `notes.md`.
- FINDING: The title and Outcome promise that an unreachable skip goes. The skip is reachable and stays, so the title should be reworded.

## Evidence
- I read the whole diff against 22d689a. The code change is in `pushed_leaks()` in `plugins/factory/scripts/train.py`, with a new `_pushed_texts()`.
  - It lists the pushed files both against the working tree and against `HEAD`, and it keeps the union.
  - Each file is read twice. One read is `git cat-file blob HEAD:<path>`, which gives a symlink's stored target. The other is the working-tree text.
  - A line is a hit if either read matches, so no existing hit is lost.
  - If git can't list the files, `UNLISTED` is returned, so the scan fails closed.
  - `docs/REFERENCE.md` and `plugins/factory/README.md` are updated to match.
- `.sdlc/work/610-*/build/land-1.gate.md` says `GATE: PASS` (`./check.sh --remote`, exit 0). I did not run the gate myself.
- `pytest tests/test_train.py -k "leak_scan_reads_what or term_in_a_pushed_file or pushed_file_list"` gave 6 passed. That covers the new symlink, dirty-tree and uncommitted cases and the earlier 594 integration tests.
- `pytest tests/test_register_github.py -k stopped_verdict` gave 1 passed.
