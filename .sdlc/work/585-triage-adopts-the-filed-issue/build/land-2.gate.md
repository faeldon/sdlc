GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 594-landing-scans-every-pushed-file/build/land-4.gate.md attempt 1
Remote: bisect_remote
Build: 4f6938a60c587cbb
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 601.4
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
    
    scripts/register_github.py:650: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    1 failed, 2146 passed, 33 skipped in 369.42s (0:06:09)
    remote-gate-time 56.367 tests/test_autopilot.py
    remote-gate-time 2.292 tests/test_base_ci.py
    remote-gate-time 89.173 tests/test_board_browser.py
    remote-gate-time 16.024 tests/test_bugs.py
    remote-gate-time 0.031 tests/test_decision_alternatives.py
    remote-gate-time 5.834 tests/test_evals.py
    remote-gate-time 15.115 tests/test_factory_agent.py
    remote-gate-time 1.979 tests/test_factory_docs.py
    remote-gate-time 53.666 tests/test_factory_gate.py
    remote-gate-time 5.201 tests/test_factory_ui.py
    remote-gate-time 4.103 tests/test_feature_map.py
    remote-gate-time 1.919 tests/test_findings.py
    remote-gate-time 0.084 tests/test_git_template.py
    remote-gate-time 15.485 tests/test_host_cases.py
    remote-gate-time 0.822 tests/test_intake.py
    remote-gate-time 142.263 tests/test_land.py
    remote-gate-time 61.779 tests/test_pr_reading.py
    remote-gate-time 4.974 tests/test_preflight.py
    remote-gate-time 56.716 tests/test_pull_review.py
    remote-gate-time 1.131 tests/test_readiness.py
    remote-gate-time 120.323 tests/test_record_pull_request.py
    remote-gate-time 1.567 tests/test_records_ledger.py
    remote-gate-time 14.558 tests/test_retro_hosts.py
    remote-gate-time 0.305 tests/test_risk.py
    remote-gate-time 15.885 tests/test_round_gate.py
    remote-gate-time 3.384 tests/test_ship_rounds.py
    remote-gate-time 0.348 tests/test_spawn_git.py
    remote-gate-time 4.029 tests/test_suite_shape.py
    remote-gate-time 15.561 tests/test_train_lifecycle.py
    remote-gate-time 4.349 tests/test_tune.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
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
    FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
    Remote gate red (red at gate (3): pytest, gate (2): pytest): run 51927935024
    check.sh --failed: running the whole check: attempt 1's tail names 19 test ids for 1 failed

## Attempt 2

Verdict: PASS
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 594-landing-scans-every-pushed-file/build/land-5.gate.md attempt 1
Remote: bisect_remote
Build: 1a4445b5fc96776e
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 539.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

      ❯ skills: sdlc:release
      ❯ skills: sdlc:retro
      ❯ skills: sdlc:review-pr
      ❯ skills: sdlc:setup
      ❯ skills: sdlc:ship
      ❯ skills: sdlc:spec
      ❯ skills: sdlc:status
      ❯ skills: sdlc:triage
      ❯ skills: sdlc:uninstall
      ❯ skills: sdlc:update
      ❯ agents: sdlc:docs
      ❯ agents: sdlc:insight
      ❯ agents: sdlc:reviewer
      ❯ agents: sdlc:security
      ❯ agents: sdlc:ui
      ❯ agents: sdlc:ux
    
    Hosts not read for: hooks (1), skills (18)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory/.claude-plugin/plugin.json
    
    Provides:
    
      ❯ hooks: SessionStart compact command "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py instruct --hook"
      ❯ skills: sdlc-factory:autopilot
      ❯ skills: sdlc-factory:build
      ❯ skills: sdlc-factory:decide
      ❯ skills: sdlc-factory:eval
      ❯ skills: sdlc-factory:instruct
      ❯ skills: sdlc-factory:land
      ❯ skills: sdlc-factory:review
      ❯ skills: sdlc-factory:spike
      ❯ agents: sdlc-factory:approver
      ❯ agents: sdlc-factory:arbiter
      ❯ agents: sdlc-factory:autopilot-planner
      ❯ agents: sdlc-factory:builder
      ❯ agents: sdlc-factory:intent-writer
      ❯ agents: sdlc-factory:resolver
      ❯ agents: sdlc-factory:reviewer-behaviour
      ❯ agents: sdlc-factory:reviewer-code
      ❯ agents: sdlc-factory:reviewer-docs
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer
    
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    check.sh --failed: running the whole check: attempt 1's tail names 2 test ids for 1 failed
