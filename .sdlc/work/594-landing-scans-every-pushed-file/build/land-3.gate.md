GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 599-hold-waits-through-a-landing/build/land-3.gate.md attempt 1
Remote: bisect_remote
Build: 7d89befc847e7f06
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 511.2
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 50%]
    ........................................................................ [ 52%]
    ........................................................................ [ 54%]
    ........................................................................ [ 56%]
    ........................................................................ [ 58%]
    ........F............................................................... [ 60%]
    ........................................................................ [ 63%]
    ........................................................................ [ 65%]
    ........................................................................ [ 67%]
    ........................................................................ [ 69%]
    ........................................................................ [ 71%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ........................................................................ [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ...................................................................      [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    E           assert 33019 <= 33000
    
    tests/test_skills.py:1816: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    assert 33019 <= 33000
    1 failed, 3306 passed in 379.95s (0:06:19)
    remote-gate-time 0.020 tests/test_ci.py
    remote-gate-time 0.915 tests/test_comment_health.py
    remote-gate-time 11.350 tests/test_deploy.py
    remote-gate-time 1.693 tests/test_deprecations.py
    remote-gate-time 7.228 tests/test_evals.py
    remote-gate-time 14.442 tests/test_factory_park.py
    remote-gate-time 5.182 tests/test_factory_ui.py
    remote-gate-time 4.704 tests/test_feature_map.py
    remote-gate-time 23.838 tests/test_gate_queue.py
    remote-gate-time 0.085 tests/test_git_template.py
    remote-gate-time 23.548 tests/test_hand_gate.py
    remote-gate-time 15.432 tests/test_host_cases.py
    remote-gate-time 0.622 tests/test_indicators.py
    remote-gate-time 74.528 tests/test_land_pr.py
    remote-gate-time 3.836 tests/test_metrics.py
    remote-gate-time 94.398 tests/test_modules.py
    remote-gate-time 0.286 tests/test_playbook.py
    remote-gate-time 66.244 tests/test_pr_reading.py
    remote-gate-time 6.010 tests/test_preflight.py
    remote-gate-time 107.819 tests/test_register_github.py
    remote-gate-time 111.392 tests/test_release_pull_request.py
    remote-gate-time 95.483 tests/test_retro.py
    remote-gate-time 0.313 tests/test_risk.py
    remote-gate-time 18.764 tests/test_sdlc.py
    remote-gate-time 3.631 tests/test_setup_lifecycle.py
    remote-gate-time 0.631 tests/test_ship_ledger.py
    remote-gate-time 2.377 tests/test_ship_marker.py
    remote-gate-time 0.995 tests/test_short_questions.py
    remote-gate-time 32.029 tests/test_skills.py
    remote-gate-time 2.633 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    Remote gate red (red at gate (1): pytest, gate (4): pytest): run 51912332911
    check.sh --failed: running the whole check: attempt 1's tail names 2 test ids for 1 failed
