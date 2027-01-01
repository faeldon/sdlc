GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --round --remote
Scope: round
Worktree: 9d791c56fa3fb8789691025846271ddd05255b89
Changed: 37f6c978febc6427aaefabc8d430d5bd9be18be9c101c53ae482623d74c9de10
Weighed: round_check 495.0s here, round_remote 63.3s overhead, so remote
Remote: round_remote
Build: 6b3918ae7a4d47e2
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 403.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 71%]
    ........................................................................ [ 75%]
    ........................................................................ [ 78%]
    ........................................................................ [ 82%]
    ........................................................................ [ 85%]
    ........................................................................ [ 89%]
    ..........................................F............................. [ 92%]
    ........................................................................ [ 96%]
    .....................................................................    [100%]
    =================================== FAILURES ===================================
    _ test_every_portable_test_s_helpers_name_their_encoding[test_pull_request.py] _
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    test_file = PosixPath('/home/<name>/work/<checkout>/tests/test_pull_request.py')
    
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(test_file, CONFTEST)
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_pull_request.py: a portable test's helper names no encoding at ['_git:46', '_repo:56', '_repo:57', '_repo:58', 'fake:334']
    E       assert ['_git:46', '...', 'fake:334'] == []
    E
    E         Left contains 5 more items, first extra item: '_git:46'
    E
    E         Full diff:
    E         - []
    E         + [
    E         +     '_git:46',
    E         +     '_repo:56',
    E         +     '_repo:57',
    E         +     '_repo:58',
    E         +     'fake:334',
    E         + ]
    
    tests/test_windows.py:553: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_pull_request.py] - AssertionError: test_pull_request.py: a portable test's helper names no encoding at ['_git:46', '_repo:56', '_repo:57', '_repo:58', 'fake:334']
    assert ['_git:46', '...', 'fake:334'] == []
    
      Left contains 5 more items, first extra item: '_git:46'
    
      Full diff:
      - []
      + [
      +     '_git:46',
      +     '_repo:56',
      +     '_repo:57',
      +     '_repo:58',
      +     'fake:334',
      + ]
    1 failed, 1980 passed, 32 skipped in 346.17s (0:05:46)
    remote-gate-time 45.082 tests/test_archive.py
    remote-gate-time 15.941 tests/test_direct_landing.py
    remote-gate-time 3.086 tests/test_factory_edits.py
    remote-gate-time 13.980 tests/test_factory_park.py
    remote-gate-time 10.093 tests/test_factory_stop.py
    remote-gate-time 9.287 tests/test_git_reads.py
    remote-gate-time 24.683 tests/test_hand_gate.py
    remote-gate-time 0.860 tests/test_intake.py
    remote-gate-time 38.368 tests/test_land_checks.py
    remote-gate-time 116.050 tests/test_land_pr.py
    remote-gate-time 29.826 tests/test_modules.py
    remote-gate-time 8.230 tests/test_patch_lifecycle.py
    remote-gate-time 6.580 tests/test_prompt_paths.py
    remote-gate-time 72.070 tests/test_record_pull_request.py
    remote-gate-time 0.792 tests/test_records_ledger.py
    remote-gate-time 89.092 tests/test_register_github.py
    remote-gate-time 0.360 tests/test_spawn_git.py
    remote-gate-time 6.071 tests/test_supervisor.py
    remote-gate-time 119.786 tests/test_train_patch.py
    remote-gate-time 21.884 tests/test_windows.py
    remote-gate-time 2.607 tests/test_worktree_lock.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_pull_request.py] - AssertionError: test_pull_request.py: a portable test's helper names no encoding at ['_git:46', '_repo:56', '_repo:57', '_repo:58', 'fake:334']
    Remote gate red (red at gate (1): pytest, gate (4): pytest): run 53099903561

## Attempt 2

Verdict: PASS
Command: ./check.sh --round --remote
Scope: round
Worktree: e7f12acf78e18e94cf3571ded8db987ab8ee29f0
Changed: 37f6c978febc6427aaefabc8d430d5bd9be18be9c101c53ae482623d74c9de10
Build: 654891466be0d8dd
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
From: check, 464.8s, ended 2027-01-01T07:00:27Z
Tree: unchanged

Last 80 lines of its output:

    its output went to the session that ran the check
