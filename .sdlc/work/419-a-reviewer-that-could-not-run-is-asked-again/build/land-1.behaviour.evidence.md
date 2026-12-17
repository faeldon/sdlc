# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e9b41275-95dd-49ff-9d4d-5f04186681da
Task: land-review

### Call 1

Command:
    git diff --stat 307a2ac0e4a2401da3d41ac2580a5e123a25609f...HEAD && ls .sdlc/work/419-*/ .sdlc/work/419-*/build 2>/dev/null
Exit: 0
Output:
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/build:
    land-1.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cat .sdlc/work/419-*/checks.md; cat .sdlc/work/419-*/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: c51f13c786dad2f7
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 440.3
    Waited: 396.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    uv run --group dev pytest tests/test_unrun.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 5.59s

### Call 4

Command:
    grep -c 'UNRUN:' plugins/factory/agents/reviewer-*.md; grep -c 'runs/unrun' AGENTS.md plugins/factory/scripts/run_state.py plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:1
    plugins/factory/agents/reviewer-code.md:1
    plugins/factory/agents/reviewer-docs.md:1
    plugins/factory/agents/reviewer-security.md:1
    plugins/factory/agents/reviewer-test.md:1
    plugins/factory/agents/reviewer-ui.md:1
    plugins/factory/agents/reviewer-ux.md:1
    AGENTS.md:1
    plugins/factory/scripts/run_state.py:1
    plugins/factory/README.md:2

