GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 32afb02b9b95d7cb
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 668.7
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

                return None, None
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
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    1 failed, 2556 passed in 331.05s (0:05:31)
    remote-gate-time 92.232 tests/test_archive.py
    remote-gate-time 52.310 tests/test_autopilot.py
    remote-gate-time 6.096 tests/test_deploy_lifecycle.py
    remote-gate-time 5.743 tests/test_evals.py
    remote-gate-time 14.499 tests/test_factory_agent.py
    remote-gate-time 13.847 tests/test_factory_sweep.py
    remote-gate-time 0.990 tests/test_folder_ignores.py
    remote-gate-time 0.063 tests/test_git_harness.py
    remote-gate-time 0.080 tests/test_git_template.py
    remote-gate-time 21.319 tests/test_hand_gate.py
    remote-gate-time 1.025 tests/test_harness.py
    remote-gate-time 11.310 tests/test_holding.py
    remote-gate-time 0.476 tests/test_indicators.py
    remote-gate-time 134.528 tests/test_land.py
    remote-gate-time 77.660 tests/test_modules.py
    remote-gate-time 9.106 tests/test_patch_round.py
    remote-gate-time 0.211 tests/test_playbook.py
    remote-gate-time 0.873 tests/test_prompts.py
    remote-gate-time 32.356 tests/test_proposal_lifecycle.py
    remote-gate-time 4.098 tests/test_push.py
    remote-gate-time 102.935 tests/test_release_pull_request.py
    remote-gate-time 0.810 tests/test_ship_ledger.py
    remote-gate-time 2.344 tests/test_ship_marker.py
    remote-gate-time 2.689 tests/test_ship_rounds.py
    remote-gate-time 2.802 tests/test_status.py
    remote-gate-time 5.583 tests/test_supervisor.py
    remote-gate-time 12.442 tests/test_surface.py
    remote-gate-time 28.018 tests/test_windows.py
    remote-gate-time 2.408 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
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
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    Remote gate red (red at gate (1): pytest, gate (2): pytest, gate (4): pytest): run 51903520479
