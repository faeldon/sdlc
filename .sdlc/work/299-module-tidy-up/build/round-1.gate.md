GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: e392c5e39584871b
Exit: 1
Seconds: 473.9
Waited: 1706.4
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 10%]
    ........................................................................ [ 11%]
    ........................................................................ [ 13%]
    ........................................................................ [ 14%]
    ........................................................................ [ 16%]
    .....................ss.....................................s.ssss...... [ 17%]
    ........................................................................ [ 19%]
    ........................................................................ [ 20%]
    ........................................................................ [ 21%]
    ........................................................................ [ 23%]
    ........................................................................ [ 24%]
    ........................................................................ [ 26%]
    ........................................................................ [ 27%]
    ........................................................................ [ 29%]
    ........................................................................ [ 30%]
    ........................................................................ [ 32%]
    ........................................................................ [ 33%]
    ........................................................................ [ 35%]
    ........................................................................ [ 36%]
    ..............................................................F......... [ 38%]
    ........................................................................ [ 39%]
    ........................................................................ [ 41%]
    ........................................................................ [ 42%]
    ........................................................................ [ 43%]
    ........................................................................ [ 45%]
    ........................................................................ [ 46%]
    ........................................................................ [ 48%]
    ........................................................................ [ 49%]
    ........................................................................ [ 51%]
    ........................................................................ [ 52%]
    ........................................................................ [ 54%]
    ........................................................................ [ 55%]
    ........................................................................ [ 57%]
    ........................................................................ [ 58%]
    ........................................................................ [ 60%]
    ........................................................................ [ 61%]
    ........................................................................ [ 62%]
    ........................................................................ [ 64%]
    ........................................................................ [ 65%]
    ........................................................................ [ 67%]
    ........................................................................ [ 68%]
    ........................................................................ [ 70%]
    ........................................................................ [ 71%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 82%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ...........................................s............................ [ 92%]
    ........................................................................ [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 98%]
    ........................................................................ [ 99%]
    .....................                                                    [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw16] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/299-module-tidy-up/.venv/bin/python
    
        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [322] == []
    E         
    E         Left contains one more item: 322
    E         Use -v to get more diff
    
    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 4886 passed, 30 skipped in 473.06s (0:07:53)

## Attempt 2

Verdict: PASS
Command: ./check.sh
Build: 98ecf60ee619370c
Exit: 0
Seconds: 421.6
Waited: 570.4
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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/299-module-tidy-up. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/299-module-tidy-up/plugins/factory/.claude-plugin/plugin.json
    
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
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/299-module-tidy-up/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
