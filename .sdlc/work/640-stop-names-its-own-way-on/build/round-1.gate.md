GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --round --remote
Scope: round
Worktree: 2adad7efe0d9d739599969fc11fdc12bcc8f1f94
Changed: 52a28f7fe5689fb16c2e74a0d7769b10e31acf381c3df1a7fdbdd2e145dcda9c
Remote: round_remote
Build: 4180ecf8d06b3f00
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 641.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

            _begin(root, capsys, "person")
            said = tmp_path / "loop.out"
            loop = subprocess.Popen(
                [sys.executable, str(SCRIPT), "train", "--run"],
                cwd=root,
                start_new_session=True,
                stdout=said.open("w", encoding="utf-8"),
                stderr=subprocess.STDOUT,
            )
            started = Path(str(flag) + ".started")
            try:
                deadline = time.monotonic() + STARTED_WITHIN
                while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
                    time.sleep(0.05)
                assert started.exists(), said.read_text(encoding="utf-8")[-2000:]
            finally:
                with contextlib.suppress(OSError):
                    os.killpg(loop.pid, signal.SIGKILL)
                loop.wait(30)
            folder = _folder(trees[1])
            assert factory.patch_state(trees[1], folder)["state"] == "running"
            code, out = _run(capsys, factory.train.cmd_train, root)
            assert (out["next"], out["change"], out.get("round")) == ("patch-check", name, 1), out
            code, out, _ = _loop(root, capsys)
    >       assert (code, out.get("done")) == (0, True), out
    E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    E       assert (1, None) == (0, True)
    E
    E         At index 0 diff: 1 != 0
    E
    E         Full diff:
    E           (
    E         -     0,
    E         ?     ^
    E         +     1,
    E         ?     ^
    E         -     True,
    E         +     None,
    E           )
    
    tests/test_train.py:7459: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    assert (1, None) == (0, True)
    
      At index 0 diff: 1 != 0
    
      Full diff:
        (
      -     0,
      ?     ^
      +     1,
      ?     ^
      -     True,
      +     None,
        )
    1 failed, 1576 passed, 1 skipped in 385.20s (0:06:25)
    remote-gate-time 15.658 tests/test_factory_agent.py
    remote-gate-time 8.965 tests/test_factory_depth.py
    remote-gate-time 1.976 tests/test_factory_eval.py
    remote-gate-time 4.591 tests/test_factory_ui.py
    remote-gate-time 3.501 tests/test_feature_map.py
    remote-gate-time 2.273 tests/test_findings.py
    remote-gate-time 0.863 tests/test_folder_ignores.py
    remote-gate-time 14.441 tests/test_host_cases.py
    remote-gate-time 0.603 tests/test_indicators.py
    remote-gate-time 9.637 tests/test_release.py
    remote-gate-time 7.799 tests/test_resolve.py
    remote-gate-time 0.234 tests/test_session_temp.py
    remote-gate-time 4.981 tests/test_setup_lifecycle.py
    remote-gate-time 1.122 tests/test_ship_ledger.py
    remote-gate-time 2.676 tests/test_stalled.py
    remote-gate-time 3.101 tests/test_status.py
    remote-gate-time 667.615 tests/test_train.py
    remote-gate-time 1.486 tests/test_upstream.py
    remote-gate-time 2.532 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    Remote gate red (red at gate (1): pytest): run 52134578310

## Attempt 2

Verdict: PASS
Command: ./check.sh --round --remote
Scope: round
Worktree: 001e16d2954bf21c6dcb22cb9035a82518a9e440
Changed: 52a28f7fe5689fb16c2e74a0d7769b10e31acf381c3df1a7fdbdd2e145dcda9c
Build: 2e20b0f566de25d8
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
From: check, 660.8s, ended 2026-12-27T16:25:33Z
Tree: unchanged

Last 80 lines of its output:

    its output went to the session that ran the check
