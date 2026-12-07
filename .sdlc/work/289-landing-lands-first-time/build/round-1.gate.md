GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: e4cae998537dc9fa
Exit: 1
Seconds: 362.0
Waited: 77.2
Tree: unchanged

Last 80 lines of its output:

    >       assert cfg == {
                "reviewers": FULL,
                "rounds": 3,
                "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
                "models": {},
                "mode": "auto",
                "land": {"auto": True, "batch": 5, "moves": 3},
                "ui": factory.DEFAULTS["ui"],
                "gate_jobs": 1,
                "park": {"exit": None, "deadline": 60, "retry": 5},
            }
    E       AssertionError: assert {'reviewers':...els': {}, ...} == {'reviewers':...els': {}, ...}
    E         
    E         Omitting 8 identical items, use -vv to show
    E         Differing items:
    E         {'land': {'auto': True, 'batch': 5, 'moves': 3, 'behind': 20}} != {'land': {'auto': True, 'batch': 5, 'moves': 3}}
    E         Use -v to get more diff
    
    tests/test_factory_loop.py:55: AssertionError
    ______________________ test_every_prompt_part_is_rendered ______________________
    [gw7] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/289-landing-lands-first-time/.venv/bin/python
    
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2270/popen-gw7/test_every_prompt_part_is_rend0')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10e3be840>
    
        @needs_files
        def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
            """164 R4: every part of every file is sent by some golden case, and every file and part on
            disk is one the script declares."""
            seen = set()
            real = factory.prompt_part
        
            def spy(name: str, key: str, /, **values) -> str:
                seen.add((name, key))
                return real(name, key, **values)
        
            monkeypatch.setattr(factory, "prompt_part", spy)
            for name in CASES:
                _render(name, tmp_path, monkeypatch)
            declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    >       assert declared - seen == set()
    E       AssertionError: assert {('land-revie..., 'resolved')} == set()
    E         
    E         Extra items in the left set:
    E         ('land-review', 'resolved')
    E         ('land-review', 'replayed')
    E         Use -v to get more diff
    
    tests/test_prompts.py:584: AssertionError
    ______ test_every_prompt_matches_its_recorded_copy[land-review-resolved] _______
    [gw15] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/289-landing-lands-first-time/.venv/bin/python
    
    name = 'land-review-resolved'
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2270/popen-gw15/test_every_prompt_matches_its_32')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10e311af0>
    
        @pytest.mark.parametrize("name", sorted(CASES))
        def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
            told = _render(name, tmp_path, monkeypatch)
            path = RECORDED / f"{name}.txt"
            if os.environ.get("SDLC_RECORD_PROMPTS"):
                path.parent.mkdir(exist_ok=True)
                path.write_text(told, encoding="utf-8", newline="\n")
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'Change folde...er a finding.' == 'Change folde...er a finding.'
    E         
    E         Skipping 111 identical leading characters in diff, use -v to show
    E         - nto main, its conflicts resolved while landing, in build/land-1.md. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit this round rebased the change onto. main may have moved since: a commit on it that isn't in that diff is not the change's, and a move is the script's to catch before the close, never a finding.
    E         ?           ^^^         ^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E         + nto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit ...
    E         
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    
    tests/test_prompts.py:512: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-review-resolved]
    3 failed, 4737 passed, 30 skipped in 361.41s (0:06:01)

## Attempt 2

Verdict: PASS
Command: ./check.sh
Build: 641e6a00e7824383
Exit: 0
Seconds: 297.9
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

      ❯ skills: sdlc:drop
      ❯ skills: sdlc:health
      ❯ skills: sdlc:idea
      ❯ skills: sdlc:intent
      ❯ skills: sdlc:publish
      ❯ skills: sdlc:release
      ❯ skills: sdlc:retro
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
    
    Hosts not read for: hooks (1), skills (17)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/289-landing-lands-first-time. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/289-landing-lands-first-time/plugins/factory/.claude-plugin/plugin.json
    
    Provides:
    
      ❯ skills: sdlc-factory:autopilot
      ❯ skills: sdlc-factory:build
      ❯ skills: sdlc-factory:decide
      ❯ skills: sdlc-factory:eval
      ❯ skills: sdlc-factory:land
      ❯ skills: sdlc-factory:review
      ❯ skills: sdlc-factory:spec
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
    
    Hosts not read for: skills (7)
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/289-landing-lands-first-time/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
