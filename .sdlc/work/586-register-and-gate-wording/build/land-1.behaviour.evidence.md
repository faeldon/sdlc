# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99619870-73b7-4979-86be-bf0c9f3df8e6
Task: land-review

### Call 1

Command:
    W=.sdlc/work/586-register-and-gate-wording && cat $W/intent.md; ls $W $W/build; cat $W/build/land-1.md | head -50; git diff 5f7fece9c71ec680e6f83c78830123905e888459...HEAD --stat
Exit: 0
Output:
     .../runs/resolver.sessions                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../586-register-and-gate-wording/runs/step.md     |   7 +
     docs/REFERENCE.md                                  |   2 +-
     guide/process.md                                   |   7 +-
     plugins/factory/agents/arbiter.md                  |   3 +-
     plugins/factory/agents/reviewer-behaviour.md       |   3 +-
     plugins/factory/agents/reviewer-code.md            |   3 +-
     plugins/factory/agents/reviewer-docs.md            |   3 +-
     plugins/factory/agents/reviewer-security.md        |   3 +-
     plugins/factory/agents/reviewer-test.md            |   3 +-
     plugins/factory/agents/reviewer-ui.md              |   3 +-
     plugins/factory/agents/reviewer-ux.md              |   3 +-
     scripts/sdlc.py                                    |   4 +-
     skills/idea/SKILL.md                               |  22 +-
     templates/inbox.md                                 |   7 +-
     tests/test_bugs.py                                 |  12 +-
     48 files changed, 1368 insertions(+), 36 deletions(-)

### Call 2

Command:
    W=.sdlc/work/586-register-and-gate-wording && cat $W/checks.md; git diff 5f7fece...HEAD -- scripts guide templates skills docs plugins/factory/agents/arbiter.md tests | head -250; grep -rn "at ship" skills/idea/SKILL.md; uv run --quiet --script scripts/sdlc.py drift; echo exit $?; tail -15 $W/build/round-1.gate.md
Exit: 0
Output:
          }
        }
      }
    }
    exit 0
        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/586-register-and-gate-wording/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    for f in plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-*.md; do tr -s '[:space:]' ' ' < "$f" | grep -cF "(a landing round always runs \`check\`; a \`Scope: bisect\` attempt in its record is the bisect's, which lands nothing)"; done | tr '\n' ' '; grep -rn "at ship" scripts/sdlc.py | grep -i "removes\|retires"; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_skills.py 2>&1 | tail -3; grep -E "^(Result|Scope|Exit)" .sdlc/work/586-register-and-gate-wording/build/round-1.gate.md | head
Exit: 0
Output:
    1 1 1 1 1 1 1 1 ........................................................................ [ 92%]
    ........................................................                 [100%]
    776 passed in 22.26s
    Scope: round
    Exit: 0
    Scope: round
    Exit: 0

