GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 592-offer-hold-and-build/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: 842807ecd7e710ce
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 494.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 68%]
    ........................................................................ [ 70%]
    ........................................................................ [ 73%]
    ........................................................................ [ 75%]
    ........................................................................ [ 77%]
    ........................................................................ [ 80%]
    ........................................................................ [ 82%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ..........................................................ssssssssssssss [ 95%]
    sssssssssssssssss.......s............................................... [ 97%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [345] == []
    E
    E         Left contains one more item: 345
    E
    E         Full diff:
    E         - []
    E         + [
    E         +     345,
    E         + ]
    
    tests/test_feature_map.py:366: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [345] == []
    
      Left contains one more item: 345
    
      Full diff:
      - []
      + [
      +     345,
      + ]
    1 failed, 2834 passed, 120 skipped in 409.90s (0:06:49)
    remote-gate-time 98.799 tests/test_archive.py
    remote-gate-time 74.037 tests/test_board.py
    remote-gate-time 91.792 tests/test_board_browser.py
    remote-gate-time 4.803 tests/test_evals.py
    remote-gate-time 0.024 tests/test_evidence.py
    remote-gate-time 14.325 tests/test_factory_agent.py
    remote-gate-time 2.751 tests/test_factory_docs.py
    remote-gate-time 1.066 tests/test_factory_eval.py
    remote-gate-time 49.657 tests/test_factory_gate.py
    remote-gate-time 215.954 tests/test_factory_seed.py
    remote-gate-time 15.330 tests/test_factory_sweep.py
    remote-gate-time 5.177 tests/test_feature_map.py
    remote-gate-time 0.839 tests/test_folder_ignores.py
    remote-gate-time 23.209 tests/test_gate_queue.py
    remote-gate-time 0.085 tests/test_git_template.py
    remote-gate-time 10.017 tests/test_holding.py
    remote-gate-time 0.585 tests/test_indicators.py
    remote-gate-time 4.454 tests/test_nits.py
    remote-gate-time 1.065 tests/test_output_checks.py
    remote-gate-time 8.505 tests/test_patch_round.py
    remote-gate-time 1.174 tests/test_readiness.py
    remote-gate-time 29.852 tests/test_record_lifecycle.py
    remote-gate-time 4.298 tests/test_register_edits.py
    remote-gate-time 105.636 tests/test_retro.py
    remote-gate-time 16.026 tests/test_retro_hosts.py
    remote-gate-time 0.052 tests/test_run_records.py
    remote-gate-time 4.716 tests/test_setup_lifecycle.py
    remote-gate-time 0.431 tests/test_spawn_git.py
    remote-gate-time 2.854 tests/test_stalled.py
    remote-gate-time 3.808 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [345] == []
    Remote gate red (red at gate (2): pytest): run 51898955556
    check.sh --failed: running the whole check: attempt 1's tail names 2 test ids for 1 failed
