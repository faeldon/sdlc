GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: beac96e77f1ea18d
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 642.8
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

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
    1 failed, 2276 passed, 33 skipped in 471.28s (0:07:51)
    remote-gate-time 2.835 tests/test_base_ci.py
    remote-gate-time 1.013 tests/test_comment_health.py
    remote-gate-time 0.030 tests/test_decision_alternatives.py
    remote-gate-time 8.334 tests/test_evals.py
    remote-gate-time 17.500 tests/test_factory_agent.py
    remote-gate-time 20.954 tests/test_factory_decisions.py
    remote-gate-time 20.353 tests/test_factory_sweep.py
    remote-gate-time 0.452 tests/test_groups.py
    remote-gate-time 0.216 tests/test_lifecycles.py
    remote-gate-time 65.002 tests/test_machine.py
    remote-gate-time 7.297 tests/test_patch_lifecycle.py
    remote-gate-time 1.227 tests/test_prompts.py
    remote-gate-time 38.037 tests/test_proposal_lifecycle.py
    remote-gate-time 1.424 tests/test_readiness.py
    remote-gate-time 34.852 tests/test_record_lifecycle.py
    remote-gate-time 97.579 tests/test_register_github.py
    remote-gate-time 6.160 tests/test_register_lands.py
    remote-gate-time 13.077 tests/test_release.py
    remote-gate-time 19.835 tests/test_round_gate.py
    remote-gate-time 3.311 tests/test_ship_marker.py
    remote-gate-time 1.375 tests/test_short_questions.py
    remote-gate-time 0.407 tests/test_spawn_git.py
    remote-gate-time 5.485 tests/test_suite_shape.py
    remote-gate-time 513.987 tests/test_train.py
    remote-gate-time 18.307 tests/test_train_lifecycle.py
    remote-gate-time 4.334 tests/test_unrun.py
    remote-gate-time 2.805 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [345] == []
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    Remote gate red (red at gate (3): pytest, gate (1): pytest): run 51897917763
