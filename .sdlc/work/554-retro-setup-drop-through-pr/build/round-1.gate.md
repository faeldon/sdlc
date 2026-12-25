GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh --round
Scope: round
Worktree: ca00f1fd480df22171323cc3068ee74f6240ceeb
Untracked: 4
Changed: 8036c7959074875032532c71dfed0b3522e6cbf14bbb2233d3b0a0abf4273659
Build: fb3fc290d896aaa7
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 368.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    
    tests/test_stage_lifecycle.py:976: AssertionError
    ______________________ test_every_fixed_term_has_an_entry ______________________
    [gw4] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/.venv/bin/python
    
        def test_every_fixed_term_has_an_entry() -> None:
            """R11: a stage, tier, impact, nit cost or value, review pass, skill, board column or trailer
            the code fixes, with no entry in the feature map, fails here."""
            entries = _entries()
            assert {"stage: build", "Tier 0", "/sdlc-factory:build", "Needs you", "Sdlc-Skill"} <= (
                _fixed_terms()
            ), "the terms are read from the code"
    >       assert sorted(_fixed_terms() - set(entries)) == []
    E       AssertionError: assert ['Sdlc-Counted'] == []
    E         
    E         Left contains one more item: 'Sdlc-Counted'
    E         Use -v to get more diff
    
    tests/test_feature_map.py:86: AssertionError
    _________________ test_prose_counts_each_of_the_plugins_skills _________________
    [gw4] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1078/popen-gw4/test_prose_counts_each_of_the_0')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x105584170>
    
        def test_prose_counts_each_of_the_plugins_skills(tmp_path: Path, monkeypatch) -> None:
            root = _repo(tmp_path)
            prose = _retro(root)["prose"]
            assert set(prose["skills"]) == {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
            retro = prose["skills"]["retro"]
            assert retro["est_tokens"] == retro["bytes"] // 4 and retro["script_calls"] >= 3
            # A skill's size is what every run reads; the files beside it are its branches.
            ship = prose["skills"]["ship"]
            skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
            assert ship["lines"] == len(skill.splitlines())
            beside = {p.name for p in (ROOT / "skills" / "ship").glob("*.md")} - {"SKILL.md"}
            # 170: a host never reads the skills' cases' branch, which only this repo's ship names.
            assert set(ship["branches"]) == beside - {"cases.md"}
    >       assert set(retro["branches"]) == {"insights.md"}, "189: the insights are retro's branch"
    E       AssertionError: 189: the insights are retro's branch
    E       assert {'insights.md...l-request.md'} == {'insights.md'}
    E         
    E         Extra items in the left set:
    E         'pull-request.md'
    E         Use -v to get more diff
    
    tests/test_retro.py:785: AssertionError
    __________________ test_a_retrospective_repeats_no_kept_read ___________________
    [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1078/popen-gw11/test_a_retrospective_repeats_n0')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x114bb3590>
    
        def test_a_retrospective_repeats_no_kept_read(tmp_path: Path, monkeypatch) -> None:
            """438: over a window with a release, `retro()` asks git each read the memo keeps once: no
            read of refs between them (`-c k=v log`, `tag --contains`, `for-each-ref`, `grep <rev>`)
            empties it, and `_lookback()` takes the window's own rows."""
            root = _repo(tmp_path)
            _memo_window(root, 3)
            _git(root, "tag", "v1.0.0", "HEAD~1")
            ran = _git_runs(monkeypatch)
            _retro(root)
            kept = [argv[2:] for argv in ran if sdlc._git_class(argv[3:]) == "keep"]
            repeats = sorted(argv[1:] for argv, n in Counter(kept).items() if n > 1)
    >       assert repeats == []
    E       AssertionError: assert [('rev-parse'.../heads/main')] == []
    E         
    E         Left contains one more item: ('rev-parse', '--verify', '-q', 'refs/heads/main')
    E         Use -v to get more diff
    
    tests/test_retro.py:8112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    FAILED tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    FAILED tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills - As...
    FAILED tests/test_retro.py::test_a_retrospective_repeats_no_kept_read - Asser...
    7 failed, 8691 passed, 88 skipped in 367.56s (0:06:07)

## Attempt 2

Verdict: PASS
Command: ./check.sh --round
Scope: round
Worktree: 52ae6195de9de0c9161f373aa8df5e2a9a4da7b6
Untracked: 4
Changed: 5f9cd1c3cb9cc93d4111d2c4a276af01d8a84797f042f89e2f6e8013265434a1
Build: 4a007a607c1e0c53
Exit: 0
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 444.7
Waited: 394.0
Tree: unchanged

Last 80 lines of its output:

      ❯ skills: sdlc:intent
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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/plugins/factory/.claude-plugin/plugin.json
    
    Provides:
    
      ❯ hooks: SessionStart compact command "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py instruct --hook"
      ❯ skills: sdlc-factory:autopilot
      ❯ skills: sdlc-factory:build
      ❯ skills: sdlc-factory:decide
      ❯ skills: sdlc-factory:eval
      ❯ skills: sdlc-factory:instruct
      ❯ skills: sdlc-factory:land
      ❯ skills: sdlc-factory:review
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
    
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
