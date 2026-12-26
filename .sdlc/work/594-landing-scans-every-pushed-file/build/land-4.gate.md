GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: c1ccc766490534b7
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 563.8
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

            key = f"adopt:{ident}:{first}"
            if key not in sends(self.home):
                if first in self.view["issues"]:
                    return None, None  # a seed's holder already, or a retired one's
                found, why = self.tracker.issue(first)
                if found is None:
                    return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
                if not adoptable(found):
                    return None, None
            else:
                found = None
            labels = labels_of(entry)
    
            def landed():
                have = (self.view["issues"].get(first) or {}).get("labels") or []
                return {"number": first} if KIND_LABELS[sdlc.entry_kind(entry)] in have else None
    
            def call():
                return {"number": first}, self.tracker.edit_holder(first, add=labels)
    
    >       _, why = self.once(key, landed, call)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: _Run.once() takes 3 positional arguments but 4 were given
    
    scripts/register_github.py:658: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    1 failed, 2863 passed, 120 skipped in 309.75s (0:05:09)
    remote-gate-time 57.478 tests/test_board.py
    remote-gate-time 0.746 tests/test_comment_health.py
    remote-gate-time 9.058 tests/test_deploy.py
    remote-gate-time 11.516 tests/test_factory_agent.py
    remote-gate-time 12.284 tests/test_factory_decisions.py
    remote-gate-time 0.755 tests/test_factory_eval.py
    remote-gate-time 39.785 tests/test_factory_gate.py
    remote-gate-time 164.219 tests/test_factory_seed.py
    remote-gate-time 0.096 tests/test_failed_gate.py
    remote-gate-time 3.518 tests/test_feature_map.py
    remote-gate-time 0.049 tests/test_git_harness.py
    remote-gate-time 4.593 tests/test_git_reads.py
    remote-gate-time 0.689 tests/test_intake.py
    remote-gate-time 2.284 tests/test_metrics.py
    remote-gate-time 72.443 tests/test_modules.py
    remote-gate-time 50.946 tests/test_pr_reading.py
    remote-gate-time 0.921 tests/test_readiness.py
    remote-gate-time 88.898 tests/test_record_pull_request.py
    remote-gate-time 3.630 tests/test_register_lands.py
    remote-gate-time 11.814 tests/test_release_lifecycle.py
    remote-gate-time 3.026 tests/test_release_units.py
    remote-gate-time 17.512 tests/test_remote_gate.py
    remote-gate-time 14.616 tests/test_round_gate.py
    remote-gate-time 0.029 tests/test_run_records.py
    remote-gate-time 1.451 tests/test_ship_marker.py
    remote-gate-time 0.235 tests/test_spawn_git.py
    remote-gate-time 16.436 tests/test_stage_lifecycle.py
    remote-gate-time 2.555 tests/test_status.py
    remote-gate-time 3.366 tests/test_suite_shape.py
    remote-gate-time 2.058 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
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
    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    Remote gate red (red at gate (1): pytest, gate (2): pytest, gate (3): pytest): run 51926905840
