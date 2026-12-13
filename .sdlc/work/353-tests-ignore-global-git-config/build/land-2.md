I made the fix. All seven tests that call `monkeypatch.undo()` now keep git away from your global and system config, and each passes with a signing global config in force. I fixed this in `tests/conftest.py`, so none of those seven test files changed. The full gate didn't run: it waited 10 minutes for a gate slot (only one is free, and it was busy) and was stopped before it started.

**`tests/conftest.py`:** `git_identity` is now a session-scoped autouse fixture. It sets everything through its own `pytest.MonkeyPatch.context()`:
- `GIT_CONFIG_GLOBAL`, pointing at an empty file written once per session
- `GIT_CONFIG_NOSYSTEM=1`
- the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` name and email

A test's own `monkeypatch.undo()` only reverses that test's patches, so it can no longer remove any of these. A test that changes one of them still has it put back when the test ends. Keeping the name `git_identity` means the tests that request it by name still work (`test_function_heat.py` and `test_comment_health.py`).

The identity had to move as well. Once the isolation survived `undo()`, `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` and `test_a_stop_that_asks_spends_the_yes` still failed with "Author identity unknown". `undo()` had removed the author variables, and the empty global config has no `user.name`. Before, your own `~/.gitconfig` filled that gap without anyone noticing.

**`tests/test_suite_shape.py`:** new test `test_a_tests_own_undo_keeps_git_from_the_persons_config`, marked `portable`. It patches something, calls `monkeypatch.undo()`, then checks that both config variables and the author identity are still set. Before the fixture change it failed at its first assertion, the `GIT_CONFIG_GLOBAL` check. I also added `import os` to the file.

**Signing check:** I ran the 38 tests below with `GIT_CONFIG_GLOBAL` pointing at a file that sets `commit.gpgsign=true` and `gpg.program=/nonexistent/gpg`, standing in for your global config. All 38 passed. Before the identity fix, the same run failed 2 of 11 (the two tests named above).

The landing's own gate will run the full suite. Note that it runs with whatever global git config the landing machine has.

## Evidence

$ GIT_CONFIG_GLOBAL=/tmp/353-hostile/gitconfig uv run --group dev pytest -q tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was tests/test_holding.py::test_a_stop_that_asks_spends_the_yes tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_suite_shape.py tests/test_function_heat.py tests/test_comment_health.py
$ uv run --group dev ruff check tests/conftest.py tests/test_suite_shape.py && uv run --group dev ruff format --check tests/conftest.py tests/test_suite_shape.py
