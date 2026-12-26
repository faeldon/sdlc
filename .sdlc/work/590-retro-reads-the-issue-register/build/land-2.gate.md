GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 599-hold-waits-through-a-landing/build/land-2.gate.md attempt 1
Remote: bisect_remote
Build: dbeeece17d977d93
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 624.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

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
    
    tests/test_train.py:7338: AssertionError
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
    1 failed, 1979 passed, 33 skipped in 329.58s (0:05:29)
    remote-gate-time 0.026 tests/test_evidence.py
    remote-gate-time 13.733 tests/test_evidence_record.py
    remote-gate-time 12.823 tests/test_factory_park.py
    remote-gate-time 3.097 tests/test_feature_map.py
    remote-gate-time 2.024 tests/test_git_harness.py
    remote-gate-time 25.504 tests/test_hand_gate.py
    remote-gate-time 3.279 tests/test_next_up.py
    remote-gate-time 0.874 tests/test_output_checks.py
    remote-gate-time 3.942 tests/test_push.py
    remote-gate-time 1.122 tests/test_readiness.py
    remote-gate-time 34.099 tests/test_record_lifecycle.py
    remote-gate-time 1.654 tests/test_records_ledger.py
    remote-gate-time 6.628 tests/test_register_lands.py
    remote-gate-time 16.157 tests/test_release.py
    remote-gate-time 7.128 tests/test_resolve.py
    remote-gate-time 0.278 tests/test_risk.py
    remote-gate-time 21.594 tests/test_sdlc.py
    remote-gate-time 0.233 tests/test_session_temp.py
    remote-gate-time 2.740 tests/test_ship_marker.py
    remote-gate-time 0.312 tests/test_spawn_git.py
    remote-gate-time 2.905 tests/test_stalled.py
    remote-gate-time 12.924 tests/test_surface.py
    remote-gate-time 431.714 tests/test_train.py
    remote-gate-time 29.198 tests/test_windows.py
    remote-gate-time 2.356 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    Remote gate red (red at gate (1): pytest): run 51908228719
    check.sh --failed: running the whole check: attempt 1's tail names 2 test ids for 1 failed
