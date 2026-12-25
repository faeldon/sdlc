GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 460124bc7f2e9a92
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 532.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

      ?                     ^ ^ ^ ---  -
      +         'tests/test_function_heat.py',
      ?                     ^^^^^ ^^ ^
      -         'tests/test_holding.py',
      -         'tests/test_inbox.py',
      ?                     ^^^ ^
      +         'tests/test_groups.py',
      ?                     ^^ ^^^
      -         'tests/test_lifecycles.py',
      ?                     - ^^ ^^^^
      +         'tests/test_indicators.py',
      ?                      ^^^ ^^^^
      +         'tests/test_intake.py',
                'tests/test_machine.py',
      -         'tests/test_records_ledger.py',
      ?                      ^ --- -------
      +         'tests/test_metrics.py',
      ?                     +++ ^
      -         'tests/test_register_github.py',
      ?                     ^ -- ----------
      +         'tests/test_modules.py',
      ?                     ^^^^^
      +         'tests/test_nits.py',
      +         'tests/test_patch_round.py',
      +         'tests/test_readiness.py',
      +         'tests/test_record_pull_request.py',
      +         'tests/test_registry.py',
                'tests/test_remote_gate.py',
      -         'tests/test_retro.py',
      ?                       ^^
      +         'tests/test_resolve.py',
      ?                       ^ +++
      -         'tests/test_retro_hosts.py',
      -         'tests/test_round_gate.py',
                'tests/test_short_questions.py',
                'tests/test_stage_lifecycle.py',
                'tests/test_stalled.py',
      +         'tests/test_status.py',
      +         'tests/test_supervisor.py',
                'tests/test_train.py',
      -         'tests/test_unrun.py',
      ?                      ^^^^
      +         'tests/test_update.py',
      ?                      ^^^^^
      -         'tests/test_work_folder.py',
            ],
        ]
    1 failed, 2730 passed, 2 skipped in 458.29s (0:07:38)
    remote-gate-time 81.747 tests/test_adoption.py
    remote-gate-time 2.695 tests/test_base_ci.py
    remote-gate-time 0.666 tests/test_defaults.py
    remote-gate-time 12.366 tests/test_deploy.py
    remote-gate-time 6.085 tests/test_evals.py
    remote-gate-time 0.021 tests/test_evidence.py
    remote-gate-time 10.263 tests/test_factory_depth.py
    remote-gate-time 2.062 tests/test_factory_docs.py
    remote-gate-time 1.360 tests/test_factory_edits.py
    remote-gate-time 45.045 tests/test_factory_gate.py
    remote-gate-time 3.718 tests/test_feature_map.py
    remote-gate-time 0.070 tests/test_git_template.py
    remote-gate-time 12.308 tests/test_holding.py
    remote-gate-time 0.568 tests/test_inbox.py
    remote-gate-time 0.181 tests/test_lifecycles.py
    remote-gate-time 75.126 tests/test_machine.py
    remote-gate-time 1.058 tests/test_records_ledger.py
    remote-gate-time 89.087 tests/test_register_github.py
    remote-gate-time 23.438 tests/test_remote_gate.py
    remote-gate-time 97.445 tests/test_retro.py
    remote-gate-time 12.646 tests/test_retro_hosts.py
    remote-gate-time 14.756 tests/test_round_gate.py
    remote-gate-time 1.168 tests/test_short_questions.py
    remote-gate-time 23.924 tests/test_stage_lifecycle.py
    remote-gate-time 3.590 tests/test_stalled.py
    remote-gate-time 357.879 tests/test_train.py
    remote-gate-time 5.241 tests/test_unrun.py
    remote-gate-time 2.099 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_remote_gate.py::test_a_full_run_s_shards_hold_the_whole_suite - AssertionError: assert [['tests/test...ark.py', ...]] == [['tests/test...nce.py', ...]]
    Remote gate red (red at gate (4): pytest): run 51863669361
