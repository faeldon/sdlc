# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5446d091-71c3-48a0-b980-b2bdfa28a80b
Task: review

### Call 1

Command:
    ls -R .sdlc/work/294-open-a-waiting-seed-held && git status --short && git log --oneline -5
Exit: 0
Output:
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right

### Call 2

Command:
    git diff -- scripts/sdlc.py plugins/factory skills docs
Exit: 0
Output:
     `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
     `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    -register and not being built. An idea or a bug may also carry a `Theme:` line, as every nit
    +register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    +names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    +`/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    +hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    +by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    +with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    +those changes' numbers. An idea or a bug may also carry a `Theme:` line, as every nit
     does, a `Priority: high|med|low` line (`check` reports any other word, and a `Priority:` on a
     nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
     plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`. Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 6a82480a..5fb18661 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -52,6 +52,14 @@ It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, wri
    ...
    </persisted-output>

### Call 3

Command:
    git diff -- tests
Exit: 0
Output:
    +        root,
    +        _entry("2026-10-01", "Reopen drafts"),
    +        _after("2026-10-02", "Share drafts", "Reopen drafts"),
    +        _entry("2026-10-03", "Sync drafts"),
    +    )
    +    _write(
    +        root,
    +        ".sdlc/work/009-reopen/intent.md",
    +        "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
    +        "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
    +    )
    +    monkeypatch.chdir(root)
    +    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    +    sdlc.main()
    +    data = json.loads(capsys.readouterr().out)["next_up"]
    +    assert set(data) == {"items", "warnings", "seeds"}
    +    assert data["seeds"]["2026-10-02-1"]["depends_on"] == ["009"]
    +    a = sdlc.analyze(root)
    +    want = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
    +    assert json.dumps(data["items"]) == json.dumps(want["items"])

### Call 4

Command:
    ls -R /tmp/b294.22ph4p 2>/dev/null | head -20; ls .sdlc/work/294-open-a-waiting-seed-held/checks.md 2>/dev/null
Exit: 1
Output:
    cmp.py
    drop.sh
    e2e.sh
    host
    run2

    /tmp/b294.22ph4p/host:

    /tmp/b294.22ph4p/run2:
    host

    /tmp/b294.22ph4p/run2/host:

### Call 5

Command:
    grep -n -A30 '^REGISTER = ' tests/test_factory_seed.py; grep -n '^NIT\b\|^NIT =' tests/test_factory_seed.py; mktemp -d /tmp/b294r2.XXXXXX
Exit: 0
Output:
    41-
    42-It crashes.
    43-
    44-## [{FILED}] [idea] Show kept drafts
    45-
    46-Issue: #12, #15
    47-
    48-List them.
    49-
    50-## [{BAD_ISSUE}] [idea] Trim the drafts list
    51-
    52-Issue: soon
    53-
    54-Trim it.
    55-
    56-## [{NIT}] [nit] The drafts list logs twice
    57-
    58-Theme: drafts
    26:NIT = "2026-12-04-3"
    /tmp/b294r2.MhGwIw

### Call 6

Command:
    cat > /tmp/b294r2.MhGwIw/rework.sh <<'EOF'
    #!/bin/bash
    # usage: rework.sh <worktree> <scratch>: after e2e.sh and drop.sh; 001 is dropped
    W=$1; H=$2/host
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
    F() { echo; echo "=== factory.py $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@"; echo "[exit $?]"; }
    cd $H
    cat >> .sdlc/work/inbox.md <<'R'

    ## [2026-12-01-4] [idea] Share kept drafts

    After: 2026-12-01-1

    Share them.

    ## [2026-12-01-5] [nit] The drafts list logs twice

    Theme: drafts
    Cost: low
    Value: low

    Twice.
    R
    git commit -qam "more seeds"
    echo "=== a live change takes -1 again, beside the dropped 001"
    uv run --quiet --script $W/scripts/sdlc.py new keep-again --tier 1 2>&1
    T=$(ls -d $H/.claude/worktrees/*keep-again)
    I=$(ls $T/.sdlc/work/*keep-again/intent.md)
    grep -q '^idea:' $I && sed -i '' 's/^idea:.*/idea: 2026-12-01-1/' $I || sed -i '' 's/^tier: 1$/tier: 1\
    idea: 2026-12-01-1/' $I
    cat $I | head -14
    echo "=== standing of -4"
    uv run --quiet --script $W/scripts/sdlc.py status --json | python3 -c 'import json,sys; s=json.load(sys.stdin)["next_up"]["seeds"]; print(json.dumps({k:s[k] for k in ("2026-12-01-1","2026-12-01-4")}, indent=1)); print("nit in seeds:", "2026-12-01-5" in s)'
    F seed 2026-12-01-4 2026-12-01-5
    D=$H/.sdlc/reports/seeds/2026-12-01-4
    N=$(basename $T); N=${N%%-*}
    cat > $D/intent.md <<I
    ---
    id: NNN
    slug: share-drafts
    tier: 2
    stage: plan
    depends_on: [$N]
    origin: self
    idea: 2026-12-01-4
    ---

    # NNN — share-drafts

    ## Problem

    Drafts.

    ## Outcome

    - Drafts are shared.
    I
    echo "=== Tier 2 group with a nit and no spec draft"
    F start 2026-12-01-4 --for build
    EOF
    W=<path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held
    bash /tmp/b294.22ph4p/e2e.sh $W /tmp/b294r2.MhGwIw/run
Exit: 0
Output:
    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Next up: 1
        Ready to build: 0
        Needs a decision: 1
          idea  Merge kept drafts  (6d)  → /sdlc:intent 2026-12-01-3
        Themes:
          (no theme)  1 (1 idea), oldest 6d
        2 being built

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 7

Command:
    bash /tmp/b294.22ph4p/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2.MhGwIw/run
Exit: 0
Output:
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    [exit 0]
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [
        "2026-12-01-3 waits on its After: seeds, 2026-12-01-1 (no change has taken it) and 2026-12-01-2 (taken by 002-sync-drafts): it opens once a change has taken each"
      ]
    }
    [exit 1]
    {"next_up": {"items": [{"rule": "idea", "label": "idea", "title": "Keep reopened drafts", "id": "2026-12-01-1", "kind": "idea", "theme": null, "issues": [], "age_days": 6, "severity": null, "priority": null, "after": [], "command": "/sdlc:i

### Call 8

Command:
    bash /tmp/b294r2.MhGwIw/rework.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2.MhGwIw/run
Exit: 0
Output:
      "gate_jobs": 1,
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "max_runs": 29,
      "base": "main",
      "warnings": [],
      "refusals": [
        "no entry.md in .sdlc/reports/seeds/2026-12-01-4: run seed 2026-12-01-4 first"
      ],
      "question": null,
      "preview": null,
      "waits_on": [],
      "hold": null,
      "ids": null,
      "hold_only": false
    }
    [exit 1]

### Call 9

Command:
    python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py
Exit: 0
Output:
    items identical: True 45
    seeds: 52 in main's output: False
    2026-11-21-33 ready None [] [(None, False, None)]
    2026-11-22-46 ready None [] [(None, False, None)]

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ........................................                                 [100%]
    616 passed in 183.05s (0:03:03)

### Call 11

Command:
    cat > /tmp/b294r2.MhGwIw/rework2.sh <<'EOF'
    #!/bin/bash
    # usage: rework2.sh <worktree> <scratch>: after rework.sh made 003-keep-again in the host's work folder
    W=$1; H=$2/host
    F() { echo; echo "=== factory.py $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@"; echo "[exit $?]"; }
    cd $H
    I=$H/.sdlc/work/003-keep-again/intent.md
    grep -v '^idea:' $I | sed 's/^tier: 1$/tier: 1\
    idea: 2026-12-01-1/' > $I.new && mv $I.new $I
    echo "=== standing of -1 and -4"
    uv run --quiet --script $W/scripts/sdlc.py status --json | python3 -c 'import json,sys; s=json.load(sys.stdin)["next_up"]["seeds"]; print(json.dumps({k:s[k] for k in ("2026-12-01-1","2026-12-01-4")})); print("nit in seeds:", "2026-12-01-5" in s)'
    F seed 2026-12-01-4 2026-12-01-5
    cat > $H/.sdlc/reports/seeds/2026-12-01-4/intent.md <<I
    ---
    id: NNN
    slug: share-drafts
    tier: 2
    stage: plan
    depends_on: [003]
    origin: self
    idea: 2026-12-01-4
    ---

    # NNN — share-drafts

    ## Problem

    Drafts.

    ## Outcome

    - Drafts are shared.
    I
    echo "=== Tier 2 group with a nit and no spec draft"
    F start 2026-12-01-4 --for build
    EOF
    bash /tmp/b294r2.MhGwIw/rework2.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2.MhGwIw/run
Exit: 0
Output:
        "deadline": 60,
        "retry": 5
      },
      "max_runs": 29,
      "base": "main",
      "warnings": [],
      "refusals": [
        "no spec draft yet: run agent 2026-12-01-4 --task spec first"
      ],
      "question": null,
      "preview": null,
      "waits_on": [],
      "hold": null,
      "ids": [
        "2026-12-01-4",
        "2026-12-01-5"
      ],
      "hold_only": true
    }
    [exit 1]

### Call 12

Command:
    bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2.MhGwIw/run3
Exit: 0
Output:
    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Next up: 1
        Ready to build: 0
        Needs a decision: 1
          idea  Merge kept drafts  (6d)  → /sdlc:intent 2026-12-01-3
        Themes:
          (no theme)  1 (1 idea), oldest 6d
        2 being built

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 13

Command:
    git -C <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/

## Run 2

Session: d4fd5f78-9c2a-44d8-b369-9b3b9867a31c
Task: mend

### Call 1

Command:
    ls -la /tmp/b294r2.MhGwIw /tmp/b294.22ph4p; ls -R .sdlc/work/294-open-a-waiting-seed-held; git status --short; git log --oneline -8
Exit: 0
Output:
    spec-writer.sessions
    step.md
    stopped.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M tests/test_factory_seed.py
     M tests/test_next_up.py
    ?? .sdlc/work/294-open-a-waiting-seed-held/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right
    dc525a39 File 2026-12-07-22
    573a5a6c Retire 2026-10-27-10, 2026-11-19-78, 2026-11-20-60, 2026-11-21-25, 2026-11-22-18, 2026-11-22-20, 2026-12-04-38, 2026-12-07-20
    a9f99180 File 2026-12-07-21

### Call 2

Command:
    mktemp -d /tmp/b294r2m.XXXXXX
Exit: 0
Output:
    /tmp/b294r2m.YuwGyn

### Call 3

Command:
    bash /tmp/b294.22ph4p/e2e.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn
Exit: 0
Output:
    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Next up: 1
        Ready to build: 0
        Needs a decision: 1
          idea  Merge kept drafts  (6d)  → /sdlc:intent 2026-12-01-3
        Themes:
          (no theme)  1 (1 idea), oldest 6d
        2 being built

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 4

Command:
    bash /tmp/b294.22ph4p/drop.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn
Exit: 0
Output:
      "closes": [],
      "origin": "self",
      "intent_template": "<path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/templates/intent.md",
      "outcomes": null,
      "ids_from": "local",
      "base": "main",
      "worktree_setup": null,
      "depends_on": [],
      "warnings": []
    }
    [exit 0]
    {
      "seed": "2026-12-01-3",
      "folder": ".sdlc/reports/seeds/2026-12-01-3",
      "refusals": [
        "2026-12-01-3 waits on its After: seeds, 2026-12-01-1 (no change has taken it) and 2026-12-01-2 (taken by 002-sync-drafts): it opens once a change has taken each"
      ]
    }
    [exit 1]
    {"next_up": {"items": [{"rule": "idea", "label": "idea", "title": "Keep reopened drafts", "id": "2026-12-01-1", "kind": "idea", "theme": null, "issues": [], "age_days": 6, "severity": null, "priority": null, "after": [], "command": "/sdlc:i

### Call 5

Command:
    bash /tmp/b294r2.MhGwIw/rework.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn
Exit: 0
Output:
      "gate_jobs": 1,
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "max_runs": 29,
      "base": "main",
      "warnings": [],
      "refusals": [
        "no entry.md in .sdlc/reports/seeds/2026-12-01-4: run seed 2026-12-01-4 first"
      ],
      "question": null,
      "preview": null,
      "waits_on": [],
      "hold": null,
      "ids": null,
      "hold_only": false
    }
    [exit 1]

### Call 6

Command:
    bash /tmp/b294r2.MhGwIw/rework2.sh <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held /tmp/b294r2m.YuwGyn
Exit: 0
Output:
        "deadline": 60,
        "retry": 5
      },
      "max_runs": 29,
      "base": "main",
      "warnings": [],
      "refusals": [
        "no spec draft yet: run agent 2026-12-01-4 --task spec first"
      ],
      "question": null,
      "preview": null,
      "waits_on": [],
      "hold": null,
      "ids": [
        "2026-12-01-4",
        "2026-12-01-5"
      ],
      "hold_only": true
    }
    [exit 1]

### Call 7

Command:
    python3 /tmp/b294.22ph4p/cmp.py <path-to-clone>/scripts/sdlc.py <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/scripts/sdlc.py
Exit: 0
Output:
    items identical: True 45
    seeds: 52 in main's output: False
    2026-11-21-33 ready None [] [(None, False, None)]
    2026-11-22-46 ready None [] [(None, False, None)]

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ........................................                                 [100%]
    616 passed in 57.88s

### Call 9

Command:
    git diff -- skills/intent/SKILL.md plugins/factory/skills/build/SKILL.md plugins/factory/README.md scripts/sdlc.py tests/test_next_up.py tests/test_factory_seed.py
Exit: 0
Output:
    +number out), and a Tier 2 whose group holds no nit skips the spec-writer. Its question then offers
    +the hold alone, with `draft the spec now` beside it, and the hold opens the change with no spec, at `stage: plan`, so its spec
    +is drafted when the hold is released, on that day's base. A seed that can't be opened is refused
    +with its reason: it waits on `After:` seeds no change has taken (each named), an open change
    +already takes it, or no entry has the id.
    +
     What stays deterministic, and the person's, is manual mode's:

     - **The stages.** `factory.py` refuses a step the change's tier and `stage:` don't allow, and
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index 84bee9c8..0bd84535 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -276,9 +276,12 @@ intent is drafted from: `ids` (the group), `entries` (each one's `id`, `kind`, `
     and `origin`), the lead's `kind` and `title`, and the group's `idea` (its ideas and bugs), `fixes`
     (its bugs), `nits` (its nits), `closes` (every `Issue:` number), `origin` (`host` when any entry
     says `Origin: host`), with `intent_template`, `outcomes` (each open outcome's `id` and `name`, null
    -with no product doc), `ids_from` and `base`. **If there are refusals, show them and stop.** It
    ...
    </persisted-output>

