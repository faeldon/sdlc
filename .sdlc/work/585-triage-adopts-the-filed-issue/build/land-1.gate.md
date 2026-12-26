GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 599-hold-waits-through-a-landing/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: 60719a67d98baffb
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 981.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    
            def landed():
                have = (self.view["issues"].get(first) or {}).get("labels") or []
                return {"number": first} if KIND_LABELS[sdlc.entry_kind(entry)] in have else None
    
            def call():
                return {"number": first}, self.tracker.edit_holder(first, add=labels)
    
    >       _, why = self.once(key, landed, call)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: _Run.once() takes 3 positional arguments but 4 were given
    
    scripts/register_github.py:650: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_triage_on_issues - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_triage_tells_an_adopted_issue_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    16 failed, 2153 passed, 1 skipped in 424.90s (0:07:04)
    remote-gate-time 101.096 tests/test_archive.py
    remote-gate-time 56.971 tests/test_checkout.py
    remote-gate-time 0.921 tests/test_defaults.py
    remote-gate-time 1.778 tests/test_deprecations.py
    remote-gate-time 0.037 tests/test_evidence.py
    remote-gate-time 16.429 tests/test_factory_agent.py
    remote-gate-time 10.132 tests/test_factory_depth.py
    remote-gate-time 50.059 tests/test_factory_gate.py
    remote-gate-time 21.682 tests/test_factory_loop.py
    remote-gate-time 12.994 tests/test_factory_park.py
    remote-gate-time 216.080 tests/test_factory_seed.py
    remote-gate-time 34.566 tests/test_factory_spike.py
    remote-gate-time 2.105 tests/test_findings.py
    remote-gate-time 0.920 tests/test_folder_ignores.py
    remote-gate-time 1.185 tests/test_function_heat.py
    remote-gate-time 23.785 tests/test_gate_queue.py
    remote-gate-time 0.393 tests/test_inbox.py
    remote-gate-time 91.784 tests/test_modules.py
    remote-gate-time 7.144 tests/test_prompt_paths.py
    remote-gate-time 5.087 tests/test_register_edits.py
    remote-gate-time 107.353 tests/test_register_github.py
    remote-gate-time 4.371 tests/test_release_units.py
    remote-gate-time 20.654 tests/test_round_gate.py
    remote-gate-time 0.953 tests/test_ship_ledger.py
    remote-gate-time 2.990 tests/test_stalled.py
    remote-gate-time 4.916 tests/test_suite_shape.py
    remote-gate-time 5.320 tests/test_supervisor.py
    remote-gate-time 3.315 tests/test_update.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_triage_on_issues - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_register_github.py::test_triage_tells_an_adopted_issue_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    Remote gate red (red at gate (1): pytest, gate (2): pytest): run 51904653430
    check.sh --failed: running the whole check: attempt 1's tail names 19 test ids for 1 failed
