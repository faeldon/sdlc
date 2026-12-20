# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9bc0020-b2ea-48cb-8771-5a8602f48dae
Task: patch

### Call 1

Command:
    uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_another_close_started_in_the_gap_is_never_run
Exit: 1
Output:
    >       assert out["deploy"] == {
                "command": f'sh "{tmp_path}/deploy.sh" 001',
                "ran": False,
                "why": "another close started its deploy",
            }
    E       assert {'state': 'done'} == {'command': '...d its deploy'}
    E
    E         Left contains 1 more item:
    E         {'state': 'done'}
    E         Right contains 3 more items:
    E         {'command': 'sh '
    E                     '"<tmp>/pytest-of-<user>/pytest-3050/test_a_deploy_another_close_st0/deploy.sh" '
    E                     '001',...
    E
    E         ...Full output truncated (3 lines hidden), use '-vv' to show

    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_deploy.py:511: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_deploy.py::test_a_deploy_another_close_started_in_the_gap_is_never_run
    1 failed in 1.16s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_another_close_started_in_the_gap_is_never_run
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.87s

### Call 3

Command:
    grep -n '3\.1\.0\|remove_in' .sdlc/work/488-deploy-reports-facts-only/plan.md .sdlc/work/488-deploy-reports-facts-only/notes.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_deprecations.py
Exit: 0
Output:
    ........................................................................ [ 94%]
    ....                                                                     [100%]
    76 passed in 21.83s

### Call 5

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_deploy.py && uv run --group dev ruff format --check scripts/closing.py tests/test_deploy.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 488
Exit: 0
Output:
          "command": "! grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills && test \"$(grep -c '^\\[\\[shim\\]\\]' .sdlc/deprecations.toml)\" -ge
          "exit": 0,
          "passed": true,
          "seconds": 0.3,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs say two states",
          "command": "! grep -n 'SDLC-OWED' AGENTS.md README.md docs/FEATURES.md plugins/factory/README.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md && ! grep -n 'land_deploy' -A3 scrip
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

