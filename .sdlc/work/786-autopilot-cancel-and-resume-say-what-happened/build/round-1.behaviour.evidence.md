# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 80edc780-36e0-4cae-9041-cf29eb8754d0
Task: review

### Call 1

Command:
    cd .sdlc/work/786-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 82fb52554867e4737b0a93d22aec9fa9e03df00a | tail -15
Exit: 0
Stages: 0 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 00268410bccaacf089d0dd4360cea1e67ba0d24a
    Changed: dd89aa8160ae5b6a14669e219bade82808e1a8e8ccb112f37178acf64bceab0c
    Build: 118a7e755355ec71
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 216.5s, ended 2026-12-31T04:05:18Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     plugins/factory/README.md                 |  18 ++-
     plugins/factory/scripts/autopilot.py      | 153 ++++++++++++++++++----
     plugins/factory/skills/autopilot/SKILL.md |   9 +-
     tests/test_autopilot.py                   | 204 +++++++++++++++++++++++++++++-
     tests/test_modules.py                     |   5 +-
     5 files changed, 347 insertions(+), 42 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/786-*/ && git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a -- plugins/factory/scripts/autopilot.py plugins/factory/skills/autopilot/SKILL.md; grep -nE 'Offer|recommend' plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    +carrying it on with `--resume`, which the person's own scheduled task runs, or they do in a
    +terminal, never this session:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    @@ -219,8 +221,9 @@ Then tell them, in a few lines built from `--begin`'s `resume`, how to have the
     itself if its loop's process ends (this session closed, the machine restarted): a local scheduled
     task in Claude Desktop, run every `resume.every`, in the folder `resume.folder`, with
     `resume.prompt` pasted as printed. Say what the task needs: the app running, the computer awake,
    -and permission to run that one command, granted by the task's permission mode or an allow rule of
    -their own, since the plugin proposes none. Say that a missed run is made up once, and a tick with
    +and permission to run that one command, the plugin proposing none: recommend an allow rule of
    +their own naming `resume.command` exactly, as `Bash(<resume.command>)`, over a broad permission
    +mode for the task, which lets it run anything. Say that a missed run is made up once, and a tick with
     nothing to resume changes nothing; that `--cancel` (this skill again) stops the run for good; and
     that the task can be deleted once the run ends. These lines approve nothing, and this session
     never runs `resume.command` itself.
    38:as seen, and a blocking call with the option its raiser recommended, each as autopilot's, never
    90:it starts, stops and lands nothing itself. Offer both ways on for a stopped run: `--cancel`, or
    224:and permission to run that one command, the plugin proposing none: recommend an allow rule of

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/786-*/ && uv run --group dev pytest tests/test_autopilot.py -q -k "cancel or resume or breakaway or detached or start" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 13.54s

