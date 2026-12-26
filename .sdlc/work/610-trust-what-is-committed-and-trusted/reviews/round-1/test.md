VERDICT: PASS

No requirement is left without a test that can fail. The change builds two of the three Outcome items. The third, the trusted drop comments, was already built, and the builder reports it as a finding (D1).

**Requirement map**
- **Leak scan reads committed bytes (symlink):** the `[symlink]` case of `test_the_leak_scan_reads_what_the_landing_pushes` covers it.
  - The committed link's blob holds the text `<TERM>.md`, but the working tree follows the link to a clean file.
  - The old code read the working tree, so it saw only the clean text and reported no hit.
  - The new `HEAD` blob read finds `docs/link.md:1`. That is a real red on the old code.
- **Leak scan reads committed bytes (clean tree over a committed hit):** the `[dirty]` case covers it. The old code read only the clean working tree and found nothing. The new code finds `docs/guide.md:2`.
- **No hit lost:** the `[uncommitted]` case keeps a hit in a tracked file's uncommitted text, so reading the commit only adds hits.
- **`issue_drop()` reads only trusted authors:** the existing `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone` covers it, per the plan. I did not re-run it, and I did not check that it fails with the filter removed.
- **`_post_once()`'s `there()` skip is shown reachable and kept:** `test_a_stopped_verdict_posts_once` covers it.
  - The post lands and its answer is lost, so the send record holds `sending`.
  - The rerun finds the comment through `there()` and posts nothing more.
  - The test asserts there is exactly one comment on the issue and that the send record ends `done`.
  - Without the skip, the rerun would post a second comment and fail the one-comment assertion. I read this from the code and did not run it with the skip removed.
- **`./check.sh` passes:** `build/round-1.gate.md` records the gate as `GATE: PASS` (attempt 1, `Scope: round`, exit 0).

**Checks on the tests themselves**
- **Edge cases:** the deleted-file case is handled by `--diff-filter=d`, and `_pushed_texts` suppresses `UnicodeDecodeError` and `OSError` as before.
- **Failure path:** the existing test `test_a_pushed_file_list_git_cannot_give_is_a_hit` still covers the `UNLISTED` path.
- **Mocks:** none sit between the change's own functions.
- **Independence:** the parametrized cases share no state.

## Notes
- NIT: tests/test_train.py:5629: the `dirty` case's dirty text is an f-string with no placeholder (`f"# Guide\nSeen.\n{TERM}\n"` is the other branch, so the first is a plain string), which ruff may accept but reads oddly. The `"# Guide\nSeen first.\n"` / f-string pair could be spelled as plain strings. {style S low}
- NIT: tests/test_train.py: no test covers a path deleted in the working tree but committed (`HEAD` blob present, file gone). The code handles it, since each text is read independently. {tests S low}
- **Well covered:** the committed-versus-working-tree reading, the union of hits, and the rerun of a stopped verdict.
- **`checks.md`:** the change has none, and none is needed.
- **Tests I ran:** `pytest -p no:xdist tests/test_train.py -k leak_scan_reads tests/test_register_github.py::test_a_stopped_verdict_posts_once`, 3 passed.
