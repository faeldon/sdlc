GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --round --remote
Scope: round
Worktree: 3a274090a2b0e693aed65a792bed38f266cb07fd
Changed: bac37d5c42be183adec1dd8c45f49e2c64ea9896a2bd7fb81b1ab6de58580da5
Remote: round_remote
Build: 35917ccf3431cb60
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 635.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 11%]
    ........................................................................ [ 14%]
    ........................................................................ [ 18%]
    ........................................................................ [ 22%]
    ........................................................................ [ 26%]
    ........................................................................ [ 29%]
    ........................................................................ [ 33%]
    ........................................................................ [ 37%]
    ........................................................................ [ 41%]
    ........................................................................ [ 44%]
    ........................................................................ [ 48%]
    ........................................................................ [ 52%]
    ........................................................................ [ 56%]
    ........................................................................ [ 59%]
    ........................................................................ [ 63%]
    ........................................................................ [ 67%]
    ........................................................................ [ 70%]
    ........................................................................ [ 74%]
    ........................................................................ [ 78%]
    ........................................................................ [ 82%]
    ........................................................................ [ 85%]
    ........................................................................ [ 89%]
    ........................................................................ [ 93%]
    ........................................................................ [ 97%]
    .......................................................                  [100%]
    =================================== FAILURES ===================================
    __________ test_the_land_skill_runs_accept_only_for_checks_not_passed __________
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
        def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
            """308 R11: the land skill's Step 3 runs `accept` only for a change whose checks aren't
            `passed`: the train runs a passed change's checks again as stacked."""
            text = LAND_SKILL.read_text(encoding="utf-8")
            step3 = " ".join(text.split("## Step 3", 1)[1].split("\n## ", 1)[0].split())
            first = step3.split("factory.py accept <NNN>", 1)[0]
    >       assert "for a change with `checks` not `passed`" in first, first[-400:]
    E       AssertionError: n `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `accept` names each change whose acceptance checks are still to run before its commit, read on its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through `sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/
    E       assert 'for a change with `checks` not `passed`' in '— The train, unattended **First, what the yes approved running**, each command named here and never in a rule this sk...empt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/'
    
    tests/test_land.py:3398: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed - AssertionError: n `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `accept` names each change whose acceptance checks are still to run before its commit, read on its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through `sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/
    assert 'for a change with `checks` not `passed`' in '— The train, unattended **First, what the yes approved running**, each command named here and never in a rule this sk...empt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/'
    1 failed, 1926 passed in 502.93s (0:08:22)
    remote-gate-time 107.547 tests/test_adoption.py
    remote-gate-time 118.091 tests/test_archive.py
    remote-gate-time 2.929 tests/test_base_ci.py
    remote-gate-time 67.209 tests/test_checkout.py
    remote-gate-time 1.163 tests/test_comment_health.py
    remote-gate-time 1.557 tests/test_factory_eval.py
    remote-gate-time 15.046 tests/test_factory_tune.py
    remote-gate-time 0.202 tests/test_failed_gate.py
    remote-gate-time 2.343 tests/test_findings.py
    remote-gate-time 26.791 tests/test_gate_queue.py
    remote-gate-time 0.114 tests/test_git_template.py
    remote-gate-time 17.065 tests/test_host_cases.py
    remote-gate-time 0.988 tests/test_indicators.py
    remote-gate-time 2.034 tests/test_intake.py
    remote-gate-time 182.465 tests/test_land.py
    remote-gate-time 142.075 tests/test_land_pr.py
    remote-gate-time 4.616 tests/test_next_up.py
    remote-gate-time 8.577 tests/test_patch_lifecycle.py
    remote-gate-time 25.746 tests/test_patch_round.py
    remote-gate-time 32.737 tests/test_record_lifecycle.py
    remote-gate-time 5.401 tests/test_register_lands.py
    remote-gate-time 12.748 tests/test_release.py
    remote-gate-time 135.269 tests/test_release_pull_request.py
    remote-gate-time 4.978 tests/test_release_units.py
    remote-gate-time 20.397 tests/test_retro_hosts.py
    remote-gate-time 0.417 tests/test_risk.py
    remote-gate-time 21.937 tests/test_round_gate.py
    remote-gate-time 3.970 tests/test_ship_rounds.py
    remote-gate-time 4.574 tests/test_unrun.py
    remote-gate-time 3.684 tests/test_update.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: landing.accept_due reads the state: list it
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    FAILED tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed - AssertionError: n `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `accept` names each change whose acceptance checks are still to run before its commit, read on its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through `sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/
    Remote gate red (red at gate (1): pytest, gate (3): pytest): run 52100759205

## Attempt 2

Verdict: PASS
Command: ./check.sh --round --remote
Scope: round
Worktree: 90685ddecf15be788b89f83cbe7aa3b75c1a7d1e
Changed: bca58c0e297214ebfe2b4bc2d17dde98d4891b2325a472271f0c04cbf92ca429
Remote: round_remote
Build: 035d411efa1608db
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 814.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/632-landing-runs-once-on-the-yes. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/632-landing-runs-once-on-the-yes/plugins/factory/.claude-plugin/plugin.json
    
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
      ❯ skills: sdlc-factory:tune
      ❯ agents: sdlc-factory:approver
      ❯ agents: sdlc-factory:arbiter
      ❯ agents: sdlc-factory:autopilot-planner
      ❯ agents: sdlc-factory:builder
      ❯ agents: sdlc-factory:intent-writer
      ❯ agents: sdlc-factory:marshal
      ❯ agents: sdlc-factory:resolver
      ❯ agents: sdlc-factory:reviewer-behaviour
      ❯ agents: sdlc-factory:reviewer-code
      ❯ agents: sdlc-factory:reviewer-docs
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer
    
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/632-landing-runs-once-on-the-yes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
