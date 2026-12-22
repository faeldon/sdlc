# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc90d9dd-d184-443e-9510-b2ea6e95791d
Task: rework

### Call 1

Command:
    cat .sdlc/work/524-status-gives-the-orientation/reviews/round-1/verified.md; ls .sdlc/work/524-status-gives-the-orientation; cat .sdlc/work/524-status-gives-the-orientation/decisions.md 2>/dev/null; git status --short; sed -n 46,62p skills/status/SKILL.md; sed -n 230,262p skills/status/SKILL.md; grep -n "Landing now" -A8 skills/status/factory.md; grep -n "in flight" skills/status/*.md
Exit: 75
Output:
    524-status-gives-the-orientation: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    grep -n "as a step only once" -B2 -A3 docs/REFERENCE.md; git grep -n "in flight" -- skills/status plugins/factory/prompts/orienting.md README.md docs/FEATURES.md
Exit: 0
Output:
    1005-Each open change's line ends with when it was last touched: its branch's own last commit, or the
    1006-newest file its worktree has changed. One untouched for a day is `quiet`, and `/sdlc:status`
    1007:gives finishing an open change as a step only once it is, or once the change needs the person or
    1008-has stalled: any other touched since has a session on it. A
    1009-factory run its supervisor stopped (`runs/stopped.md`, at `stage: build`) reads `stopped` in place
    1010-of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
    plugins/factory/prompts/orienting.md:21:- `sdlc.py status` (and `status --json` where a figure is needed): the changes in flight and
    plugins/factory/prompts/orienting.md:131:- The changes in flight and where they really are: whether landing together settles a conflict
    plugins/factory/prompts/orienting.md:139:The scripts supply facts (what is in flight and each one's step and open decisions, what waits on
    skills/status/SKILL.md:54:`· quiet, touched 2d ago`. A change that isn't quiet is **in flight**: a session is most likely on
    skills/status/SKILL.md:58:line, the step that moves it on, under its title: it is neither in flight nor merely quiet, but
    skills/status/SKILL.md:65:/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight. While a

### Call 3

Command:
    python3 - <<'E'
    p='docs/REFERENCE.md'
    s=open(p,encoding='utf-8').read()
    a='''gives finishing an open change as a step only once it is, or once the change needs the person or
    has stalled: any other touched since has a session on it. A
    '''
    assert s.count(a)==1
    s=s.replace(a,'''gives an open change as a step only once it is, or once the change is ready to land, needs the
    person or has stalled: any other touched since has a session on it. A
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    sed -n 1003,1010p docs/REFERENCE.md; sed -n 370,376p AGENTS.md
Exit: 0
Output:
    other) is a `⚠`, never a `vet` problem.

    Each open change's line ends with when it was last touched: its branch's own last commit, or the
    newest file its worktree has changed. One untouched for a day is `quiet`, and `/sdlc:status`
    gives an open change as a step only once it is, or once the change is ready to land, needs the
    person or has stalled: any other touched since has a session on it. A
    factory run its supervisor stopped (`runs/stopped.md`, at `stage: build`) reads `stopped` in place
    of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
    **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's `yes, for the
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`
    never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each reads the other's files with copies of
    its parsing, pinned by tests, and the factory README's *What sdlc reads and writes of the factory's*

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py accept 524 | grep '"name"\|"passed"'
Exit: 0
Output:
          "name": "The report's layout",
          "passed": true,
          "name": "The order of picks",
          "passed": false,
          "name": "A patch round is a wait",
          "passed": true,
          "name": "The side file",
          "passed": true,
          "name": "Still one call",
          "passed": true,
          "name": "One layout",
          "passed": true,
          "name": "The docs",
          "passed": true,
      "passed": false,

### Call 5

Command:
    awk 'length($0)>100' skills/status/*.md; git status --short; git rev-parse --short HEAD; grep -n "round" .sdlc/work/524-status-gives-the-orientation/plan.md | head
Exit: 0
Output:
    3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
       one already at `stage: build` or later — finish what's started before opening more. Its command is
     M AGENTS.md
     M README.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/524-status-gives-the-orientation/
    ?? skills/status/factory.md
    856d6961
    38:  round's wait), Step 3 rewritten. `skills/status/factory.md` (new): the factory's judgment.

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 524
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs",
          "command": "r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && printf '%s' \"$r\" | grep -qF '`■ Factory: enabled`, on' && printf '%s' \"$r\" | grep -qF '`■ Train`, after those states' && printf '%s' \"$r\" | grep -qF 'A run that ended
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "856d69613b2e3ac3ed57abdfc263fec011df260c",
      "problems": [],
      "warnings": []
    }

### Call 7

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompt_paths.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 37%]
    ........................................................................ [ 49%]
    ........................................................................ [ 61%]
    ........................................................................ [ 74%]
    ........................................................................ [ 86%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    583 passed in 48.89s

### Call 8

Command:
    ! git grep -n "as a step only once it is, or once the change needs the person" -- docs README.md plugins skills
Exit: 75
Output:
    524-status-gives-the-orientation: the machine's slots stayed short for 302.5s, so the command didn't run

