# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a5cb514a-c984-4ca8-8be1-4fc5b1de9b2d
Task: review

### Call 1

Command:
    git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a -- plugins/factory/README.md | head -150; ls .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/ .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/build; cat .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/build/round-3.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    round-3.gate.md
    round-3.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c716a0135f2cab1a0f6d09801c58e899ea85654b
    Changed: dd89aa8160ae5b6a14669e219bade82808e1a8e8ccb112f37178acf64bceab0c
    Build: b855991e3335a79d
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 210.7s, ended 2026-12-31T04:27:42Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/786-*/ && grep -n "CANCEL_DONE\|CANCEL_WAIT\|CANCEL_ENDED" plugins/factory/scripts/autopilot.py | head -20; cat .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/checks.md; awk 'length>100' plugins/factory/README.md | sed -n 1,3p | cut -c1-60
Exit: 0
Stages: 0 0 0
Output:
    > reads each section's name, that line and that block, nothing else.

    ## Step 0 names --resume as the other way on for a stopped run

    Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

    ```sh
    grep -qzE 'Offer[[:space:]]+both[[:space:]]+ways[[:space:]]+on[[:space:]]+for[[:space:]]+a[[:space:]]+stopped[[:space:]]+run' plugins/factory/skills/autopilot/SKILL.md
    ```

    ## The skill recommends an allow rule naming resume.command exactly

    Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

    ```sh
    grep -qzE 'recommend[[:space:]]+an[[:space:]]+allow[[:space:]]+rule[[:space:]]+of[[:space:]]+their[[:space:]]+own[[:space:]]+naming[[:space:]]+`resume.command`[[:space:]]+exactly' plugins/factory/skills/autopilot/SKILL.md
    ```
    in the same code, or on every overlap when none is. The hold
    /sdlc:intent ── /sdlc-factory:build, the supervisor ────────
      a person      spec-writer drafts a Tier 2's spec

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/786-*/ && grep -c "Offer both ways on for a stopped run\|Offer  *both" plugins/factory/skills/autopilot/SKILL.md; grep -n "Offer" plugins/factory/skills/autopilot/SKILL.md | head -3; grep -n "recommend an allow rule" plugins/factory/skills/autopilot/SKILL.md; grep -n "own naming\|resume.command" plugins/factory/skills/autopilot/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
    1
    90:it starts, stops and lands nothing itself. Offer both ways on for a stopped run: `--cancel`, or
    224:and permission to run that one command, the plugin proposing none: recommend an allow rule of
    225:their own naming `resume.command` exactly, as `Bash(<resume.command>)`, over a broad permission
    229:never runs `resume.command` itself.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/786-*/ && sed -n 224,226p plugins/factory/skills/autopilot/SKILL.md; sed -n 90,91p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    and permission to run that one command, the plugin proposing none: recommend an allow rule of
    their own naming `resume.command` exactly, as `Bash(<resume.command>)`, over a broad permission
    mode for the task, which lets it run anything. Say that a missed run is made up once, and a tick with
    it starts, stops and lands nothing itself. Offer both ways on for a stopped run: `--cancel`, or
    carrying it on with `--resume`, which the person's own scheduled task runs, or they do in a

