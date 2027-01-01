# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 676640f2-f45f-4114-8f78-783742e7214e
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/811-query-change-records/.sdlc/work/811-query-change-records && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Git history holds a lot about each change: its checks and which tests failed, its reviews, agent
    sessions, costs and step times. Two things are hard to get out of it.

    - **Each new question needs a new script** (`2027-01-01-2`). The records are text spread over
      thousands of files in the commits before each `Close`. `sdlc.py retro` answers the questions it was
      written for. Any other one, asked by a person or a skill, starts with parsing the files again.
    - **Nothing says when a test last failed** (`2027-01-01-1`). A check added because models kept making
      a mistake may stop earning its time as models improve. `retro.test_times` gives each test's
      seconds, and `gate_fail` counts a change's failed gates. Neither says which test failed, when, or on
      which model, so nobody can tell a check that still catches mistakes from one that no longer does.
      It was raised from use in another repo.

    The answers are there and cheap to read. In this repo's history, read on 2027-01-01, 136 of 1,357
    gate records hold a failed attempt and 130 of those name a test: 131 distinct tests, of about 6,400
    ...
    </persisted-output>

### Call 2

Command:
    cat spec.md; echo =====; cat checks.md; echo ====; head -20 build/round-1.gate.md
Exit: 0
Output:
    ====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f1c8d8bee8d1d64e2c8a2b3ff9eb59b881eb5542
    Untracked: 2
    Changed: d85d2919e8b5b6347134be1ec439b4c4d9a74878d3ae846c5c7ce5c0a45357c5
    Build: f5e059fdf78a79d3
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 374.8s, ended 2027-01-01T01:10:46Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/811-query-change-records && S=scripts/sdlc.py; uv run --quiet --script $S records --schema | grep -c 'CREATE TABLE'; time uv run --quiet --script $S records "select count(*) from gate_attempt where verdict = 'FAIL'" | head -c 800; echo; for q in "delete from change" "select 1; select 2" "ATTACH 'x' AS y" "pragma user_version=5" "select load_extension('x')"; do uv run --quiet --script $S records "$q" 2>&1 | head -c 200; echo "exit ${PIPESTATUS[0]}"; done; ls x 2>&1; git status --porcelain | head
Exit: 0
Output:
      ]
    }
    exit
    {
      "refusals": [
        "records: the query was refused: not authorized to use function: load_extension"
      ]
    }
    exit
    ls: x: No such file or directory
     M .sdlc/setup.json
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M skills/survey/SKILL.md
     M tests/test_config_resolution.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/811-query-change-records && S=scripts/sdlc.py; uv run --quiet --script $S records "select * from change limit 1" | head -c 600; echo; uv run --quiet --script $S records "select name from change" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('more'),len(d['rows']),list(d))"; uv run --quiet --script $S config 2>&1 | grep -c guards; uv run --quiet --script $S survey 2>&1 | head -30; echo "exit $?"
Exit: 0
Output:
          "path": true,
          "loads": [
            "check.sh",
            "plugins/factory/scripts/factory.py",
            "plugins/factory/scripts/landing.py",
            "plugins/factory/scripts/patch_round.py",
            "plugins/factory/scripts/train.py",
            "scripts/board.py",
            "scripts/sdlc.py",
            "scripts/trackers/command.py"
          ],
          "failures": null
        },
        {
          "file": "tests/test_land.py",
          "seconds": 417.63,
          "share": 0.063,
          "path": true,
          "loads": [
    exit 0

### Call 5

Command:
    S=scripts/sdlc.py; uv run --quiet --script $S records "delete from change" >/dev/null 2>&1; echo exit $?; uv run --quiet --script $S records "select count(*), count(distinct name), count(distinct sha) from change" | python3 -c "import json,sys;print(json.load(sys.stdin)['rows'])"; uv run --quiet --script $S records "select tier,count(*) from change group by 1" | python3 -c "import json,sys;print(json.load(sys.stdin)['rows'])"; uv run --quiet --script $S retro 2>&1 | python3 -c "
    import json,sys;d=json.load(sys.stdin);print(json.dumps(d.get('tests',{}).get('failures'),indent=1)[:900])"
Exit: 0
Stages: 0 0
Output:
    exit 1
    [[1264, 1264, 695]]
    [['1', 603], ['2', 626], ['None', 29], ['unknown', 6]]
    {
     "state": "ok",
     "rows": [],
     "coverage": {
      "attempts": 1472,
      "failed": 139,
      "named": 0
     },
     "note": "These are minimums: a failure fixed before a gate, or found outside one, leaves no record, a gate keeps only the last lines of its output, and a test another test's output names is counted too. A test with no recorded failure may
    }

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py records "select host is null, count(*) from change group by 1" | python3 -c "import json,sys;print(json.load(sys.stdin)['rows'])"; ls ../../.git 2>/dev/null | head -1; ls <path-to-clone>/.git/sdlc-retro-cases.json 2>&1
Exit: 1
Output:
    [[0, 569], [1, 695]]
    ls: <path-to-clone>/.git/sdlc-retro-cases.json: No such file or directory

