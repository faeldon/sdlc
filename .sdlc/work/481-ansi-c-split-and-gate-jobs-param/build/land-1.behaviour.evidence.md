# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 201ca6d2-472e-4909-94d6-ef94fcf1324f
Task: land-review

### Call 1

Command:
    cd .sdlc/work/481-ansi-c-split-and-gate-jobs-param && ls && cat intent.md && ls build reviews 2>/dev/null | head -30; git diff --stat 176497defc1990dd6e64f7e763b78ff76e38f57e...HEAD
Exit: 0
Output:
     .../runs/owed.md                                   |    5 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    5 +
     .../runs/step.md                                   |    6 +
     plugins/factory/scripts/evidence.py                |   51 +-
     plugins/factory/scripts/factory.py                 |   70 +-
     scripts/factory_records.py                         |   28 +-
     scripts/sdlc.py                                    |   10 +-
     tests/test_evidence_record.py                      |   68 +
     tests/test_factory_gate.py                         |   10 +-
     tests/test_factory_loop.py                         |    2 +-
     tests/test_factory_park.py                         |   18 +-
     tests/test_factory_ui.py                           |    3 +-
     tests/test_gate_queue.py                           |   66 +-
     tests/test_hand_gate.py                            |   45 +-
     tests/test_machine.py                              |  234 +--
     tests/test_modules.py                              |    4 +-
     40 files changed, 3084 insertions(+), 250 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && cat .sdlc/work/481-ansi-c-split-and-gate-jobs-param/build/round-1.gate.md | head -20; grep -rn "gate_jobs" plugins scripts | grep -v "^.*#" | head
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: 31a5b5ce60614632
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 231.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    plugins/factory/MACHINE.md:45:   fixed weight run one at a time and don't pile up. (`gate_jobs`, which once counted the turns,
    plugins/factory/README.md:348:  three quarters of the pool, one gate on its fixed weight at a time (the top-level `gate_jobs` key
    plugins/factory/scripts/factory.py:301:    "gate_jobs": {"now": "[machine] slots"},
    scripts/sdlc.py:12555:    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_modules.py tests/test_machine.py -q 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ....................................................                     [100%]

### Call 4

Command:
    cat > /tmp/demo481.py <<'EOF'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py")
    m=importlib.util.module_from_spec(s);sys.modules["ev"]=m;s.loader.exec_module(m)
    print([n for n in dir(m) if n.startswith("_s") or "still" in n or "indent" in n])
    c="echo $'it\\'s' && true"
    print(m._split(c)); print(m._still_open(c))
    EOF
    cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && python3 -I /tmp/demo481.py
Exit: 0
Output:
    ['_indented', '_shown', '_split', '_still_open']
    ([('', "echo $'it\\'s'"), ('&&', 'true')], None)
    False

## Run 2

Session: 171d02c6-8584-4a07-a336-9f9ce2f51912
Task: land-mend
Replaced: 24a13debed8598ea

### Call 1

Command:
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_modules.py tests/test_machine.py -q
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ....................................................                     [100%]

### Call 2

Command:
    git diff --stat 176497defc1990dd6e64f7e763b78ff76e38f57e...HEAD
Exit: 0
Output:
     .../runs/owed.md                                   |    5 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    5 +
     .../runs/step.md                                   |    6 +
     plugins/factory/scripts/evidence.py                |   51 +-
     plugins/factory/scripts/factory.py                 |   70 +-
     scripts/factory_records.py                         |   28 +-
     scripts/sdlc.py                                    |   10 +-
     tests/test_evidence_record.py                      |   68 +
     tests/test_factory_gate.py                         |   10 +-
     tests/test_factory_loop.py                         |    2 +-
     tests/test_factory_park.py                         |   18 +-
     tests/test_factory_ui.py                           |    3 +-
     tests/test_gate_queue.py                           |   66 +-
     tests/test_hand_gate.py                            |   45 +-
     tests/test_machine.py                              |  234 +--
     tests/test_modules.py                              |    4 +-
     40 files changed, 3084 insertions(+), 250 deletions(-)

### Call 3

Command:
    ls .sdlc/work/481-ansi-c-split-and-gate-jobs-param/
Exit: 0
Output:
    build
    decision.md
    findings.md
    intent.md
    plan.md
    reviews
    runs

