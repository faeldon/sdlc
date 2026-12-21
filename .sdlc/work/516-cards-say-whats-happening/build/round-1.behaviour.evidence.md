# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e51f2a75-63ec-4981-89b8-4cdf6db58bec
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.sdlc/work/516-cards-say-whats-happening && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.sdlc/work/516-cards-say-whats-happening && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; head -30 build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 391.8
    Waited: 20.1
    Tree: unchanged

    Last 80 lines of its output:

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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening && grep -c "land_deploy_handover" docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; grep -F -e 'land_deploy_handover = [77]' -e 'deploy · waiting on you' -e '`waiting` on an exit' -e '`deploy.state` `waiting`' -e '- `waiting`: it exited with a code' -e '`waiting` on you' docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md | cut -c1-150; grep -n -e 'deploy that stopped' -e 'deploy waiting on the person' plugins/factory/prompts/orienting.md | cut -c1-200
Exit: 0
Output:
    docs/REFERENCE.md:3
    AGENTS.md:1
    plugins/factory/README.md:1
    skills/close/SKILL.md:1
    docs/REFERENCE.md:land_deploy_handover = [77]                 # [] by default: exits of land_deploy that hand the rest to you, recorded waiting
    docs/REFERENCE.md:- `waiting`: it exited with a code `land_deploy_handover` lists. It keeps what a stopped deploy
    docs/REFERENCE.md:stopped`, or `deploy · waiting on you`), whose drawer shows the command, how it ended (`exited
    AGENTS.md:same lock, then `stopped` once it ends any way but exit 0, or `waiting` on an exit the base's
    plugins/factory/README.md:  `waiting` on you instead: it stops the train the same way, the change landed, and the stop
    skills/close/SKILL.md:what it says; no other change closes until then. With `deploy.state` `waiting`, its exit is one
    57:1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
    61:   waits on their word too; and a deploy waiting on the person, one whose exit the base's
    125:- The host's deploy and cleanup: each close runs the deploy once, and a deploy that stopped or

### Call 4

Command:
    sed -n 55,64p plugins/factory/prompts/orienting.md | cut -c1-160
Exit: 0
Output:
    **To unblock**

    1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
       refused push.
    2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
       a drafted spec or build question awaiting its yes; a design conversation still open, which
       waits on their word too; and a deploy waiting on the person, one whose exit the base's
       `land_deploy_handover` lists, handing them its step: theirs to do, not a broken pipeline.

    **To finish**

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py -k "deploy or patch or waiting or round or precedence" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................................................ss..... [ 40%]
    ..s...s.s.....sss..s.......sssssssss..s................................. [ 81%]
    ................................                                         [100%]
    157 passed, 19 skipped in 100.76s (0:01:40)

### Call 6

Command:
    which node; uv run --group dev pytest -q -rs tests/test_board.py -k "patch or deploy or labelled" 2>&1 | tail -8
Exit: 0
Output:
    <home>/.nvm/versions/node/v20.0.0/bin/node
    SKIPPED [1] tests/test_board.py:1661: patching put back and look pending set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and gate owed set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and approver decided set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and factory building set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and spec running set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and spec waits set different stages
    SKIPPED [1] tests/test_board.py:1661: patching put back and upgraded set different stages
    50 passed, 19 skipped, 622 deselected in 34.20s

