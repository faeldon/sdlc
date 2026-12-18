# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 678caf4b-3857-45dc-884a-9fab3227a8a8
Task: review

### Call 1

Command:
    cd .sdlc/work/435-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Skills read the sweep

    Only a revert of R13's lines could take the sweep out of the build and land skills, whose rules
    `tests/test_skills.py` already holds to the commands they run.

    ```sh
    for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'After a context summary, and before answering "what'"'"'s next",' |
    ```

    ## Docs name the stalled reading

    Only a revert of R14's paragraphs could take the Stalled section, the owed record and the busy
    lock out of the docs.

    ```sh
    grep -qF '■ Stalled' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`status --json` gives every open change, under `changes`' && grep -qF 'runs/owed.md' plugins/factory/README.md && grep -qF 'sdlc-factory-busy-<c
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step && head -20 .sdlc/work/435-*/build/round-1.gate.md; for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -c 'scripts/factory.py sweep$' $f; tr -s '[:space:]' ' ' < $f | grep -cF 'After a context summary, and before answering "what'"'"'s next",'; done; grep -cF '■ Stalled' docs/REFERENCE.md; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF '`status --json` gives every open change, under `changes`'; grep -cF 'runs/owed.md' plugins/factory/README.md; grep -cF 'sdlc-factory-busy-<change>.<token>.lock' plugins/factory/README.md; grep -cF '(`sweep`, read-only' plugins/factory/README.md; grep -cF -- '- **`sweep`**:' docs/FEATURES.md;  grep -cF -- '- **`Stalled`**:' docs/FEATURES.md; grep -cF 'runs/owed.md' AGENTS.md
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    1
    1
    1
    1
    2
    1
    2
    1
    1
    1
    1
    1

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py sweep; echo "rc=$?"; git status --short | head
Exit: 0
Output:
          "next": "build",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        }
      ]
    }
    rc=0
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import sys,json;d=json.load(sys.stdin);print([ (c.get('id'),c.get('stalled')) for c in d.get('changes',[])])"; echo "rc=$?"
Exit: 0
Output:
    [(None, None), (None, None)]
    rc=0

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_sweep.py tests/test_stalled.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 8.40s

## Run 2

Session: e56c04fb-70a5-4e72-90c1-a717ea707954
Task: mend
Replaced: 4b7a4613f81b5dfe

### Call 1

Command:
    ls .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/build; cat .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/intent.md | head -60
Exit: 0
Output:
    so the card still names the step that already finished. The slot holds in the git common dir
    (`HOLD_NAME`, `machine_use()`) show what holds machine slots, but an agent session holds them per
    command, so a holdless moment doesn't mean the session has ended.

    ## Outcome

    - For each open factory change at `stage: build`, the plugin can say, read-only, what its `next`
      is as `verdicts` would read it now, whether anything the factory started is running on it (an
      agent session, a gate, a precheck), and since when it has been idle.
    - `/sdlc:status` and the board show a **Stalled** section or column for each change whose `next`
      is the supervisor's to take and on which nothing has run for more than a few minutes. Each names
      the step and the command that takes it (`/sdlc-factory:build NNN`). Each also covers a READY
      decision never handed back, which today drops out of the next landing unseen.
    - The build skill (and the land skill, for a train whose loop isn't running, which status already
      marks `loop_idle`) tells the supervisor to read that list after a context summary and before
      answering "what's next", and to take each stalled change's step as `verdicts` names it.
    - Tests cover a change with a finished builder and no new reading listed as stalled at `gate`, a
      change with a live agent session not listed, a READY change at `stage: build` listed at
      `handback`, and that the reading writes nothing.
    - `./check.sh` passes.

### Call 2

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_sweep.py tests/test_stalled.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 8.36s

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py status --json
Exit: 0
Output:
    {"next_up": {"items": [{"rule": "nits", "label": "nits", "title": "[docs] 1 open, cost S", "id": null, "kind": "nit", "theme": "docs", "age_days": 1, "command": "/sdlc:intent pay down the [docs] nits", "group": "ready"}, {"rule": "nits", "l

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py sweep
Exit: 0
Output:
        {
          "change": "435-flag-a-factory-change-idle-at-a-supervisor-step",
          "next": "mend",
          "round": null,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        },
        {
          "change": "436-setup-commits-what-it-wrote",
          "next": "build",
          "round": 1,
          "owed": "supervisor",
          "live": false,
          "idle_since": null,
          "stalled": null
        }
      ]
    }

### Call 5

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_skills.py
    ?? .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/
    ?? tests/test_factory_sweep.py
    ?? tests/test_stalled.py

### Call 6

Command:
    cat .sdlc/work/435-flag-a-factory-change-idle-at-a-supervisor-step/checks.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Skills read the sweep

    Only a revert of R13's lines could take the sweep out of the build and land skills, whose rules
    `tests/test_skills.py` already holds to the commands they run.

    ```sh
    for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'scripts/factory.py sweep$' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'After a context summary, and before answering "what'"'"'s next",' |
    ```

    ## Docs name the stalled reading

    Only a revert of R14's paragraphs could take the Stalled section, the owed record and the busy
    lock out of the docs.

    ```sh
    grep -qF '■ Stalled' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`status --json` gives every open change, under `changes`' && grep -qF 'runs/owed.md' plugins/factory/README.md && grep -qF 'sdlc-factory-busy-<c
    ```

