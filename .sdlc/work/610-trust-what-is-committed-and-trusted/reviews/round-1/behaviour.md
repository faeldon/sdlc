VERDICT: PASS

The change does what the intent says. I have no CHANGE items.

- FINDING: The title says "an unreachable skip goes", but `_post_once()`'s `there()` skip is reachable, so it stays. A test reaches it. The title no longer matches what the change does.
- FINDING: Nit 2026-12-26-31 (`issue_drop()` trusting only `TRUSTED` authors) was already done by 590's patch round, so this change builds nothing for it. That fits the intent's Outcome only because a test for it already exists.
- FINDING: `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes on the issue, not the one being posted. A stopped re-triage can lose its new verdict. The builder left this in `notes.md` as an unticked item, and ship will have to give it a disposition.

## Notes
- The change has no `checks.md`, so there is nothing to read or expect there.
- The spec names no end-to-end command. The closest paths are the change's own tests, which I ran (see Evidence).
- The leak scan now lists files against the branch point, both as the working tree has them and as `HEAD` commits them. It reads each file from the `HEAD` blob and from the working tree, and refuses a line that hits in either. That keeps the constraint that the scan loses no hit it caught before. If git can't list the files, it returns `UNLISTED`, so it still fails closed.
- I didn't run `factory.py check` or the whole suite. The gate record `build/round-1.gate.md` is `GATE: PASS`, run as `./check.sh --round --remote` with scope `round`.

## Evidence
- `pytest tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file"` gave 6 passed. That covers the new `test_the_leak_scan_reads_what_the_landing_pushes` with its symlink, dirty-tree and uncommitted cases, plus the existing 594 leak-scan tests.
- `pytest tests/test_register_github.py tests/test_archive.py -k "member_s_comment_alone or stopped_verdict_posts_once"` gave 2 passed. That covers the trusted-author drop test and the test that a stopped verdict posts once.
- I read the `train.py` diff. It matches the builder's report: `pushed_leaks()` and the new `_pushed_texts()`, with git called through `factory._git_call`, which uses `git_env()`.
- I didn't re-prove that the new tests fail on the old code. The builder reports doing that by disabling the reads. I took it from the report.
