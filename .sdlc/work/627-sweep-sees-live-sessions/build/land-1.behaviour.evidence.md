# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 82fe5254-08fc-43b6-a4c2-bf0cc4cd43db
Task: land-review

### Call 1

Command:
    ls .sdlc/work/627-sweep-sees-live-sessions .sdlc/work/627-sweep-sees-live-sessions/build; cat .sdlc/work/627-sweep-sees-live-sessions/intent.md; git diff cefff8aa6882d141831b00e49ed66c7bfb934165...HEAD --stat
Exit: 0
Output:
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  55 ++
     .../runs/machine-waits.jsonl                       |   1 +
     .../work/627-sweep-sees-live-sessions/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/session-start.jsonl                       |   7 +
     .../work/627-sweep-sees-live-sessions/runs/step.md |   7 +
     AGENTS.md                                          |  19 +-
     docs/CONTRIBUTING.md                               |   3 +
     docs/FEATURES.md                                   |   2 +-
     plugins/factory/README.md                          |   6 +-
     plugins/factory/scripts/factory.py                 |  75 +-
     plugins/factory/skills/build/SKILL.md              |   8 +-
     pyproject.toml                                     |   1 +
     tests/conftest.py                                  |  11 +
     tests/test_factory_sweep.py                        | 136 +++-
     tests/test_git_reads.py                            |   1 +
     45 files changed, 1684 insertions(+), 19 deletions(-)

### Call 2

Command:
    git diff cefff8aa6882d141831b00e49ed66c7bfb934165...HEAD -- plugins/factory/scripts/factory.py plugins/factory/skills/build/SKILL.md; cat .sdlc/work/627-sweep-sees-live-sessions/build/land-1.gate.md; ls .sdlc/work/627-sweep-sees-live-sessions/checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/627-sweep-sees-live-sessions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ls: .sdlc/work/627-sweep-sees-live-sessions/checks.md: No such file or directory

### Call 3

Command:
    which claude; (timeout 60 uv run --quiet --script plugins/factory/scripts/factory.py sweep 2>&1 | head -40); echo "exit ${PIPESTATUS[0]}"; mkdir -p /tmp/fk && printf '#!/bin/sh\necho "{not json"\n' > /tmp/fk/claude && chmod +x /tmp/fk/claude; PATH=/tmp/fk:$PATH timeout 60 uv run --quiet --script plugins/factory/scripts/factory.py sweep 2>&1 | head -20
Exit: 0
Output:
    /opt/homebrew/bin/claude
    {
      "changes": []
    }
    exit
    {
      "changes": []
    }

### Call 4

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_factory_sweep.py -q -n 2 2>&1 | tail -8; claude agents --json 2>&1 | python3 -c "import sys,json;r=json.load(sys.stdin);print(type(r).__name__,len(r),sorted({k for x in r for k in x}))"
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 7.86s
    list 6 ['cwd', 'id', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'state', 'status']

