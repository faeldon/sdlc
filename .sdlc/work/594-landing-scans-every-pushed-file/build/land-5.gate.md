GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: c1b7c03f208d82d5
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 554.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 77%]
    ........................................................................ [ 82%]
    F....................................................................... [ 86%]
    ...............................s........................................ [ 91%]
    ........................................................................ [ 96%]
    .............................................................            [100%]
    =================================== FAILURES ===================================
    ___________ test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] ___________
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0')
    capsys = <_pytest.capture.CaptureFixture object at 0x7f28848ec150>
    held = 'term'
    
        @needs_uv
        @pytest.mark.parametrize("held", ["term", "clean"])
        def test_a_term_in_a_pushed_file_is_a_red_landing_gate(tmp_path, capsys, held) -> None:
            """594: a term of the main checkout's `.sdlc/terms.local` in a doc the change edits, outside
            its folder, makes its landing gate red with nothing run, though the remote gate stand-in
            would pass where the terms aren't: the record names `<path>:<line>`, never the text, says the
            line is in the change's code or docs and offers no `defuse` for it, and the change is
            ejected. Without the term, it lands through the remote."""
            root = _repo(tmp_path)
            config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
            ignore = ".claude/worktrees/\n.sdlc/terms.local\n"
            _commit(root, {".sdlc/config.toml": config, ".gitignore": ignore}, "the gates")
            (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
            line = f"Seen at {TERM} first.\n" if held == "term" else "Seen first.\n"
            tree = _ready(root, "aa", {"docs/guide.md": f"# Guide\n{line}"})
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
            if held == "clean":
                assert readings[-1]["landed"] == [tree.name], readings[-1]
                assert "Remote: land_remote" in _landed_gate_text(root, tree.name)
                return
            ejects = [r for r in readings if r["next"] == "eject"]
            assert [r["change"] for r in ejects] == [tree.name], readings
    >       assert "(exit leak)" in ejects[0]["reason"], ejects
    E       AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    E       assert '(exit leak)' in "001-aa's patch round 2 changed nothing for a red, as patch round 1 did, and its prefix was gated again: 2 patch rounds in this train (patch-1, patch-2)"
    
    tests/test_train.py:5581: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    assert '(exit leak)' in "001-aa's patch round 2 changed nothing for a red, as patch round 1 did, and its prefix was gated again: 2 patch rounds in this train (patch-1, patch-2)"
    1 failed, 1571 passed, 1 skipped in 312.91s (0:05:12)
    remote-gate-time 14.653 tests/test_acceptance.py
    remote-gate-time 0.895 tests/test_comment_health.py
    remote-gate-time 1.614 tests/test_deprecations.py
    remote-gate-time 12.603 tests/test_factory_park.py
    remote-gate-time 33.474 tests/test_factory_spike.py
    remote-gate-time 0.134 tests/test_failed_gate.py
    remote-gate-time 4.821 tests/test_feature_map.py
    remote-gate-time 23.117 tests/test_gate_queue.py
    remote-gate-time 0.824 tests/test_harness.py
    remote-gate-time 0.265 tests/test_inbox.py
    remote-gate-time 2.054 tests/test_intake.py
    remote-gate-time 0.236 tests/test_lifecycles.py
    remote-gate-time 2.743 tests/test_metrics.py
    remote-gate-time 8.072 tests/test_patch_round.py
    remote-gate-time 1.313 tests/test_prompts.py
    remote-gate-time 2.570 tests/test_push.py
    remote-gate-time 0.788 tests/test_readiness.py
    remote-gate-time 6.672 tests/test_release.py
    remote-gate-time 6.588 tests/test_resolve.py
    remote-gate-time 15.177 tests/test_round_gate.py
    remote-gate-time 24.441 tests/test_stage_lifecycle.py
    remote-gate-time 429.352 tests/test_train.py
    remote-gate-time 3.493 tests/test_tune.py
    remote-gate-time 4.589 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_pushed_file_i0/host/.claude/worktrees/001-aa', ...}]
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 51931543411

## Attempt 2

Verdict: PASS
Command: ./check.sh --remote
Remote: land_remote
Build: d851fcbde098b0eb
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 604.3
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

      ❯ skills: sdlc:publish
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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory/.claude-plugin/plugin.json
    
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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
